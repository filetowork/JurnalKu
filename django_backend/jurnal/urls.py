from django.contrib import admin
from django.urls import path, include
from .views import DataSiswaGuruView
from django.urls import path
from . import views


urlpatterns = [

    # ==========================================
    # HALAMAN UMUM
    # ==========================================
    path(
        '',
        views.beranda_view,
        name='beranda'
    ),

    path(
        'login/',
        views.login_view,
        name='login'
    ),

    path(
        'logout/',
        views.logout_view,
        name='logout'
    ),

    path(
        'dashboard/',
        views.dashboard,
        name='dashboard'
    ),

    path(
        'tentang/',
        views.tentang_view,
        name='tentang'
    ),


    # ==========================================
    # DASHBOARD BERDASARKAN ROLE
    # ==========================================
    path(
        'admin-dashboard/',
        views.dashboard_admin,
        name='dashboard_admin'
    ),

    path(
        'guru-dashboard/',
        views.dashboard_guru,
        name='dashboard_guru'
    ),

    path(
        'orang-tua-dashboard/',
        views.dashboard_orang_tua,
        name='dashboard_orang_tua'
    ),


    # ==========================================
    # ADMIN - DATA GURU
    # ==========================================
    path(
        'admin/data-guru/',
        views.data_guru,
        name='data_guru'
    ),

    path(
        'admin/guru/tambah/',
        views.tambah_guru,
        name='tambah_guru'
    ),

    path(
        'admin/guru/edit/<int:user_id>/',
        views.edit_guru,
        name='edit_guru'
    ),

    path(
        'admin/guru/hapus/<int:user_id>/',
        views.hapus_guru,
        name='hapus_guru'
    ),


    # ==========================================
    # ADMIN - DATA SISWA
    # ==========================================
    path(
        'admin/siswa/',
        views.data_siswa,
        name='data_siswa'
    ),

    path(
        'admin/siswa/tambah/',
        views.tambah_siswa,
        name='tambah_siswa'
    ),

    path(
        'admin/siswa/edit/<int:siswa_id>/',
        views.edit_siswa,
        name='edit_siswa'
    ),

    path(
        'admin/siswa/hapus/<int:siswa_id>/',
        views.hapus_siswa,
        name='hapus_siswa'
    ),


    # ==========================================
    # ADMIN - REKAP JURNAL
    # ==========================================
    path(
        'admin/jurnal/',
        views.admin_jurnal,
        name='admin_jurnal'
    ),


    # ==========================================
    # ADMIN - LAPORAN
    # ==========================================
    path(
        'admin/laporan/',
        views.admin_laporan,
        name='admin_laporan'
    ),

    path(
        'admin/laporan/orang-tua/hapus/<int:id>/',
        views.hapus_laporan_orang_tua,
        name='hapus_laporan_orang_tua'
    ),

    path(
        'admin/laporan/siswa/hapus/<int:id>/',
        views.hapus_laporan_siswa,
        name='hapus_laporan_siswa'
    ),


    # ==========================================
    # GURU - ISI JURNAL
    # ==========================================
    path(
        'guru/jurnal/tambah/',
        views.isi_jurnal,
        name='tambah_jurnal'
    ),


    # ==========================================
    # GURU - RIWAYAT JURNAL
    # ==========================================
    path(
        'guru/riwayat-jurnal/',
        views.riwayat_jurnal,
        name='riwayat_jurnal'
    ),


    # ==========================================
    # GURU - DATA SISWA
    # ==========================================
    path(
    'guru/data-siswa/',
    DataSiswaGuruView.as_view(),
    name='data_siswa_guru'
),

    path(
        'guru/siswa/tambah/',
        views.tambah_siswa_guru,
        name='tambah_siswa_guru'
    ),

    path(
        'guru/siswa/edit/<int:id>/',
        views.edit_siswa_guru,
        name='edit_siswa_guru'
    ),

    path(
        'guru/siswa/hapus/<int:id>/',
        views.hapus_siswa_guru,
        name='hapus_siswa_guru'
    ),


    # ==========================================
    # GURU - LAPORAN PERKEMBANGAN SISWA
    # ==========================================
    path(
        'guru/laporan/',
        views.laporan_siswa_guru,
        name='laporan_siswa_guru'
    ),

    path(
        'guru/laporan/tambah/',
        views.tambah_laporan_siswa_guru,
        name='tambah_laporan_siswa'
    ),

    path(
        'guru/laporan/edit/<int:id>/',
        views.edit_laporan_siswa_guru,
        name='edit_laporan_siswa'
    ),

    path(
        'guru/laporan/hapus/<int:id>/',
        views.hapus_laporan_siswa_guru,
        name='hapus_laporan_siswa_guru'
    ),
    path(
    'guru/laporan/',
    views.laporan_siswa_guru,
    name='laporan_siswa_guru'
),

path(
    'guru/laporan/',
    views.laporan_siswa_guru,
    name='laporan_siswa_guru'
),

path(
    'guru/laporan/tambah/',
    views.tambah_laporan_siswa_guru,
    name='tambah_laporan_siswa'
),

path(
    'guru/jurnal/edit/<int:id>/',
    views.edit_jurnal,
    name='edit_jurnal'
),

path(
    'guru/jurnal/hapus/<int:id>/',
    views.hapus_jurnal,
    name='hapus_jurnal'
),  

path(
    'guru/jurnal/edit/<int:id>/',
    views.edit_jurnal,
    name='edit_jurnal'
),

path(
    'guru/jurnal/hapus/<int:id>/',
    views.hapus_jurnal,
    name='hapus_jurnal'
),
path(
    'guru/kirim-orangtua/',
    views.halaman_kirim_orangtua,
    name='halaman_kirim_orangtua'
),

path(
    'guru/kirim-orangtua/<int:id>/',
    views.kirim_laporan_orangtua,
    name='kirim_laporan_orangtua'
),

path(
    'guru/kirim-orangtua/',
    views.halaman_kirim_orangtua,
    name='halaman_kirim_orangtua'
),

path(
    'guru/kirim-orangtua/<int:id>/',
    views.kirim_laporan_orangtua,
    name='kirim_laporan_orangtua'
),

path(
    'dashboard/orang-tua/',
    views.dashboard_orang_tua,
    name='dashboard_orang_tua'
),

path(
    'guru/kirim-orangtua/',
    views.halaman_kirim_orangtua,
    name='halaman_kirim_orangtua'
),

path(
    'guru/kirim-orangtua/<int:id>/',
    views.kirim_laporan_orangtua,
    name='kirim_laporan_orangtua'
),

path(
    'dashboard/orang-tua/',
    views.dashboard_orang_tua,
    name='dashboard_orang_tua'
),

path(
    'orang-tua/laporan/pdf/<int:id>/',
    views.laporan_orang_tua_pdf,
    name='laporan_orang_tua_pdf'
),
path(
    'orang-tua/laporan/pdf/<int:id>/',
    views.laporan_orang_tua_pdf,
    name='laporan_orang_tua_pdf'
),
path(
    'orang-tua/laporan/',
    views.laporan_orang_tua,
    name='laporan_orang_tua'
),
path('guru/jurnal/tambah/', views.isi_jurnal, name='isi_jurnal'),

# ==========================================
# GURU - SMART JOURNAL ACTIVITY (IoT)
# ==========================================
path(
    'guru/smart-journal/',
    include('iot.urls')
),
path(
    'guru/smart-journal/hapus-aktivitas/<int:aktivitas_id>/',
    views.hapus_aktivitas_smart_journal,
    name='hapus_aktivitas_smart_journal'
),

path(
    'guru/smart-journal/hapus-sesi/<int:sesi_id>/',
    views.hapus_sesi_smart_journal,
    name='hapus_sesi_smart_journal'
),
]
