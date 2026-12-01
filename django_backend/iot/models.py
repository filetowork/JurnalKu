
from django.db import models


class SmartJournalSession(models.Model):

    STATUS_PILIHAN = [
        ('berlangsung', 'Berlangsung'),
        ('selesai', 'Selesai'),
    ]

    guru_id = models.PositiveIntegerField(db_index=True)

    kelas_id = models.PositiveIntegerField(db_index=True)

    mapel_id = models.PositiveIntegerField(db_index=True)

    perangkat_id = models.CharField(
        max_length=50,
        default='VIRTUAL-001'
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_PILIHAN,
        default='berlangsung'
    )

    mulai_pada = models.DateTimeField(auto_now_add=True)

    selesai_pada = models.DateTimeField(
        blank=True,
        null=True
    )

    class Meta:
        db_table = 'iot_smart_journal_session'
        ordering = ['-mulai_pada']

    def __str__(self):
        return f"Sesi kelas {self.kelas_id} - Mapel {self.mapel_id}"


class SmartJournalActivity(models.Model):

    PILIHAN_AKTIVITAS = [
        ('mulai', 'Pembelajaran Dimulai'),
        ('materi', 'Penyampaian Materi'),
        ('diskusi', 'Diskusi Kelas'),
        ('praktik', 'Praktik / Tugas'),
        ('selesai', 'Pembelajaran Selesai'),
    ]

    guru_id = models.PositiveIntegerField(db_index=True)

    sesi = models.ForeignKey(
        SmartJournalSession,
        on_delete=models.SET_NULL,
        db_column='sesi_id',
        blank=True,
        null=True,
        related_name='aktivitas'
    )

    kelas_id = models.PositiveIntegerField(
        db_index=True,
        blank=True,
        null=True
    )

    mapel_id = models.PositiveIntegerField(
        db_index=True,
        blank=True,
        null=True
    )

    aktivitas = models.CharField(
        max_length=20,
        choices=PILIHAN_AKTIVITAS
    )

    perangkat_id = models.CharField(
        max_length=50,
        default='SIM-001'
    )

    sumber = models.CharField(
        max_length=20,
        default='simulasi'
    )

    waktu = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'iot_smart_journal_activity'
        ordering = ['waktu']

    def __str__(self):
        return (
            f"{self.get_aktivitas_display()} "
            f"- Guru {self.guru_id} "
            f"- {self.perangkat_id}"
        )
