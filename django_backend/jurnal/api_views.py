
from django.db import transaction
from django.db.models import Q

from rest_framework import viewsets, status
from rest_framework.permissions import BasePermission
from rest_framework.response import Response

from .models import (
    Siswa,
    LaporanSiswa,
    LaporanOrangTua,
    OrangTuaSiswa,
)

from .serializers import SiswaSerializer
from .views import get_guru_login


class IsGuruPermission(BasePermission):
    """
    Hanya guru yang sudah login
    yang boleh mengakses API Data Siswa.
    """

    def has_permission(self, request, view):
        return get_guru_login(request) is not None


class SiswaViewSet(viewsets.ModelViewSet):
    """
    API CRUD Data Siswa untuk Guru.
    """

    serializer_class = SiswaSerializer
    permission_classes = [IsGuruPermission]

    queryset = (
        Siswa.objects
        .select_related('kelas')
        .all()
        .order_by('nama')
    )

    def destroy(self, request, *args, **kwargs):

        siswa = self.get_object()
        siswa_id = siswa.id

        try:
            with transaction.atomic():

                # 1. Ambil seluruh ID laporan milik siswa
                laporan_ids = list(
                    LaporanSiswa.objects.filter(
                        siswa_id=siswa_id
                    ).values_list('id', flat=True)
                )

                # 2. Hapus detail pengiriman laporan
                LaporanOrangTua.objects.filter(
                    Q(laporan_id__in=laporan_ids) |
                    Q(siswa_id=siswa_id)
                ).delete()

                # 3. Hapus seluruh laporan siswa
                LaporanSiswa.objects.filter(
                    siswa_id=siswa_id
                ).delete()

                # 4. Hapus relasi orang tua dengan siswa
                OrangTuaSiswa.objects.filter(
                    siswa_id=siswa_id
                ).delete()

                # 5. Hapus data siswa
                siswa.delete()

            return Response(
                {
                    'detail': 'Data siswa dan seluruh laporan terkait berhasil dihapus.',
                    'siswa_id': siswa_id,
                    'laporan_dihapus': len(laporan_ids),
                },
                status=status.HTTP_200_OK
            )

        except Exception as error:

            return Response(
                {
                    'detail': 'Gagal menghapus siswa dan data terkait.',
                    'error': str(error),
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
