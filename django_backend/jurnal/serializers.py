
from rest_framework import serializers
from .models import Siswa


class SiswaSerializer(serializers.ModelSerializer):

    nama_kelas = serializers.CharField(
        source='kelas.nama_kelas',
        read_only=True
    )

    class Meta:
        model = Siswa
        fields = [
            'id',
            'nama',
            'nis',
            'kelas',
            'nama_kelas',
            'nama_ortu',
        ]
