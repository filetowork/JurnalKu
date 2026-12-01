
from django.urls import path
from . import views
from jurnal import views as jurnal_views

urlpatterns = [
    # Halaman Smart Journal
    path(
        '',
        views.smart_journal,
        name='smart_journal'
    ),

    # Hapus aktivitas Smart Journal
    path(
        'hapus-aktivitas/<int:aktivitas_id>/',
        jurnal_views.hapus_aktivitas_smart_journal,
        name='hapus_aktivitas_smart_journal'
    ),

    # Hapus sesi Smart Journal
    path(
        'hapus-sesi/<int:sesi_id>/',
        jurnal_views.hapus_sesi_smart_journal,
        name='hapus_sesi_smart_journal'
    ),
]
