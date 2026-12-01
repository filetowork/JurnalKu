
from django.shortcuts import render, redirect
from django.contrib import messages
from django.utils import timezone
from django.views.decorators.cache import never_cache

from .models import SmartJournalSession, SmartJournalActivity

from jurnal.models import Kelas, MataPelajaran
from jurnal.views import role_required, get_guru_login


@never_cache
@role_required('guru')
def smart_journal(request):

    guru = get_guru_login(request)

    if not guru:
        messages.error(request, 'Profil guru tidak ditemukan.')
        return redirect('dashboard_guru')

    # =====================================
    # PROSES POST
    # =====================================

    if request.method == 'POST':

        aksi = request.POST.get('aksi')

        # =====================================
        # BERSIHKAN TAMPILAN AKTIVITAS
        # =====================================

        if aksi == 'bersihkan_aktivitas':

            request.session['sembunyikan_aktivitas_iot'] = True

            messages.success(
                request,
                'Tampilan aktivitas berhasil dibersihkan. Data database tetap aman.'
            )

            return redirect('smart_journal')

        # =====================================
        # BERSIHKAN TAMPILAN RIWAYAT
        # =====================================

        elif aksi == 'bersihkan_riwayat':

            request.session['sembunyikan_riwayat_iot'] = True

            messages.success(
                request,
                'Tampilan riwayat berhasil dibersihkan. Data database tetap aman.'
            )

            return redirect('smart_journal')

        # =====================================
        # MULAI PEMBELAJARAN
        # =====================================

        elif aksi == 'mulai':

            kelas_id = request.POST.get('kelas_id')
            mapel_id = request.POST.get('mapel_id')

            kelas = Kelas.objects.filter(id=kelas_id).first()
            mapel = MataPelajaran.objects.filter(id=mapel_id).first()

            if not kelas or not mapel:
                messages.error(
                    request,
                    'Kelas atau mata pelajaran tidak valid.'
                )
                return redirect('smart_journal')

            sesi_aktif = SmartJournalSession.objects.filter(
                guru_id=guru.id,
                status='berlangsung'
            ).first()

            if sesi_aktif:
                messages.warning(
                    request,
                    'Masih ada pembelajaran yang berlangsung.'
                )
                return redirect('smart_journal')

            sesi = SmartJournalSession.objects.create(
                guru_id=guru.id,
                kelas_id=kelas.id,
                mapel_id=mapel.id,
                perangkat_id='VIRTUAL-001',
                status='berlangsung'
            )

            SmartJournalActivity.objects.create(
                guru_id=guru.id,
                sesi=sesi,
                kelas_id=kelas.id,
                mapel_id=mapel.id,
                aktivitas='mulai',
                perangkat_id='VIRTUAL-001',
                sumber='simulasi'
            )

            request.session['sesi_terakhir_iot'] = sesi.id
            request.session['sembunyikan_aktivitas_iot'] = False
            request.session['sembunyikan_riwayat_iot'] = False

            messages.success(
                request,
                'Pembelajaran berhasil dimulai.'
            )

            return redirect('smart_journal')

        # =====================================
        # CATAT AKTIVITAS
        # =====================================

        elif aksi == 'catat':

            sesi_id = request.POST.get('sesi_id')
            aktivitas = request.POST.get('aktivitas')

            sesi = SmartJournalSession.objects.filter(
                id=sesi_id,
                guru_id=guru.id,
                status='berlangsung'
            ).first()

            aktivitas_valid = [
                'materi',
                'diskusi',
                'praktik'
            ]

            if not sesi:
                messages.error(
                    request,
                    'Sesi pembelajaran tidak ditemukan.'
                )
                return redirect('smart_journal')

            if aktivitas not in aktivitas_valid:
                messages.error(
                    request,
                    'Aktivitas tidak valid.'
                )
                return redirect('smart_journal')

            SmartJournalActivity.objects.create(
                guru_id=guru.id,
                sesi=sesi,
                kelas_id=sesi.kelas_id,
                mapel_id=sesi.mapel_id,
                aktivitas=aktivitas,
                perangkat_id=sesi.perangkat_id,
                sumber='simulasi'
            )

            request.session['sesi_terakhir_iot'] = sesi.id
            request.session['sembunyikan_aktivitas_iot'] = False

            messages.success(
                request,
                'Aktivitas berhasil dicatat.'
            )

            return redirect('smart_journal')

        # =====================================
        # SELESAIKAN PEMBELAJARAN
        # =====================================

        elif aksi == 'selesai':

            sesi_id = request.POST.get('sesi_id')

            sesi = SmartJournalSession.objects.filter(
                id=sesi_id,
                guru_id=guru.id,
                status='berlangsung'
            ).first()

            if not sesi:
                messages.error(
                    request,
                    'Sesi pembelajaran tidak ditemukan.'
                )
                return redirect('smart_journal')

            SmartJournalActivity.objects.create(
                guru_id=guru.id,
                sesi=sesi,
                kelas_id=sesi.kelas_id,
                mapel_id=sesi.mapel_id,
                aktivitas='selesai',
                perangkat_id=sesi.perangkat_id,
                sumber='simulasi'
            )

            sesi.status = 'selesai'
            sesi.selesai_pada = timezone.now()
            sesi.save(update_fields=['status', 'selesai_pada'])

            daftar_aktivitas = SmartJournalActivity.objects.filter(
                sesi=sesi,
                guru_id=guru.id
            ).order_by('waktu')

            nama_kelas = Kelas.objects.filter(
                id=sesi.kelas_id
            ).values_list('nama_kelas', flat=True).first()

            nama_mapel = MataPelajaran.objects.filter(
                id=sesi.mapel_id
            ).values_list('nama_mapel', flat=True).first()

            rangkuman = [
                'Rangkuman kegiatan pembelajaran:',
                f'Kelas: {nama_kelas or "-"}',
                f'Mata Pelajaran: {nama_mapel or "-"}',
                '',
                'Aktivitas pembelajaran:'
            ]

            for item in daftar_aktivitas:

                if item.aktivitas in ['mulai', 'selesai']:
                    continue

                waktu = timezone.localtime(
                    item.waktu
                ).strftime('%H:%M')

                rangkuman.append(
                    f'- {item.get_aktivitas_display()} ({waktu})'
                )

            request.session['kegiatan_iot'] = '\n'.join(rangkuman)
            request.session['sesi_terakhir_iot'] = sesi.id

            messages.success(
                request,
                'Pembelajaran selesai. Rangkuman berhasil dibuat.'
            )

            return redirect('smart_journal')

    # =====================================
    # TAMPILKAN HALAMAN SMART JOURNAL
    # =====================================

    sesi_aktif = SmartJournalSession.objects.filter(
        guru_id=guru.id,
        status='berlangsung'
    ).first()

    # =====================================
    # AMBIL NAMA KELAS DAN MAPEL SESI AKTIF
    # =====================================

    nama_kelas_aktif = '-'
    nama_mapel_aktif = '-'

    if sesi_aktif:

        nama_kelas_aktif = Kelas.objects.filter(
            id=sesi_aktif.kelas_id
        ).values_list('nama_kelas', flat=True).first() or '-'

        nama_mapel_aktif = MataPelajaran.objects.filter(
            id=sesi_aktif.mapel_id
        ).values_list('nama_mapel', flat=True).first() or '-'

    # =====================================
    # TENTUKAN SESI YANG DITAMPILKAN
    # =====================================

    sesi_tampilan = sesi_aktif

    if not sesi_tampilan:

        sesi_terakhir_id = request.session.get(
            'sesi_terakhir_iot'
        )

        if sesi_terakhir_id:

            sesi_tampilan = SmartJournalSession.objects.filter(
                id=sesi_terakhir_id,
                guru_id=guru.id
            ).first()

    # =====================================
    # AKTIVITAS SESI DARI IOT
    # =====================================

    aktivitas_sesi = []

    if sesi_tampilan:

        aktivitas_sesi = SmartJournalActivity.objects.filter(
            sesi=sesi_tampilan,
            guru_id=guru.id
        ).order_by('waktu')

    if request.session.get('sembunyikan_aktivitas_iot', False):
        aktivitas_sesi = []

    # =====================================
    # RIWAYAT SESI
    # =====================================

    riwayat_query = SmartJournalSession.objects.filter(
        guru_id=guru.id
    ).order_by('-mulai_pada')

    riwayat = []

    if not request.session.get('sembunyikan_riwayat_iot', False):

        daftar_sesi = list(riwayat_query)

        kelas_ids = {
            sesi.kelas_id
            for sesi in daftar_sesi
            if sesi.kelas_id
        }

        mapel_ids = {
            sesi.mapel_id
            for sesi in daftar_sesi
            if sesi.mapel_id
        }

        kelas_map = Kelas.objects.in_bulk(kelas_ids)
        mapel_map = MataPelajaran.objects.in_bulk(mapel_ids)

        for sesi in daftar_sesi:

            kelas_obj = kelas_map.get(sesi.kelas_id)
            mapel_obj = mapel_map.get(sesi.mapel_id)

            riwayat.append({
                'sesi': sesi,
                'nama_sesi': f'Sesi Pembelajaran #{sesi.id}',
                'nama_kelas': (
                    kelas_obj.nama_kelas
                    if kelas_obj else '-'
                ),
                'nama_mapel': (
                    mapel_obj.nama_mapel
                    if mapel_obj else '-'
                ),
            })

    # =====================================
    # RENDER HALAMAN
    # =====================================

    return render(
        request,
        'iot/smart_journal.html',
        {
            'nama_guru': request.session.get('nama', 'Guru'),

            'kelas': Kelas.objects.all().order_by('nama_kelas'),
            'mapel': MataPelajaran.objects.all().order_by('nama_mapel'),

            'sesi_aktif': sesi_aktif,
            'sesi_tampilan': sesi_tampilan,

            'nama_kelas_aktif': nama_kelas_aktif,
            'nama_mapel_aktif': nama_mapel_aktif,

            'aktivitas_sesi': aktivitas_sesi,
            'riwayat': riwayat,

            'pilihan_aktivitas': SmartJournalActivity.PILIHAN_AKTIVITAS,
        }
    )
