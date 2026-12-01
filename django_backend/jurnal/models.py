
from django.db import models


class Users(models.Model):
    nama = models.CharField(max_length=100)
    email = models.CharField(unique=True, max_length=100)
    password = models.CharField(max_length=255)
    role = models.CharField(max_length=9)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'users'


class AdminProfiles(models.Model):
    user = models.OneToOneField(
        Users, models.DO_NOTHING, db_column='user_id'
    )
    jabatan = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'admin_profiles'


class GuruProfiles(models.Model):
    user = models.OneToOneField(
        Users, models.DO_NOTHING, db_column='user_id'
    )
    nip = models.CharField(unique=True, max_length=30, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'guru_profiles'


class Kelas(models.Model):
    nama_kelas = models.CharField(unique=True, max_length=50)

    class Meta:
        managed = False
        db_table = 'kelas'


class Siswa(models.Model):
    nama = models.CharField(max_length=100)
    nis = models.CharField(unique=True, max_length=30)
    kelas = models.ForeignKey(
        Kelas, models.DO_NOTHING, db_column='kelas_id'
    )
    nama_ortu = models.CharField(max_length=50)

    class Meta:
        managed = False
        db_table = 'siswa'


class MataPelajaran(models.Model):
    nama_mapel = models.CharField(unique=True, max_length=100)

    class Meta:
        managed = False
        db_table = 'mata_pelajaran'


class JurnalMengajar(models.Model):
    guru = models.ForeignKey(
        GuruProfiles, models.DO_NOTHING, db_column='guru_id'
    )
    mapel = models.ForeignKey(
        MataPelajaran, models.DO_NOTHING, db_column='mapel_id'
    )
    kelas = models.ForeignKey(
        Kelas, models.DO_NOTHING, db_column='kelas_id'
    )
    tanggal = models.DateField()
    topik = models.CharField(max_length=255)
    kegiatan = models.TextField(blank=True, null=True)
    jumlah_hadir = models.IntegerField()
    catatan = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'jurnal_mengajar'


class LaporanSiswa(models.Model):
    guru = models.ForeignKey(
        GuruProfiles, models.DO_NOTHING, db_column='guru_id'
    )
    siswa = models.ForeignKey(
        Siswa, models.DO_NOTHING, db_column='siswa_id'
    )
    periode = models.CharField(max_length=100)
    ringkasan = models.TextField()
    status = models.CharField(max_length=20, blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'laporan_siswa'


class LaporanOrangTua(models.Model):
    laporan = models.ForeignKey(
        LaporanSiswa, models.DO_NOTHING, db_column='laporan_id'
    )
    nama_ortu = models.CharField(max_length=50)
    tanggal_kirim = models.DateTimeField(blank=True, null=True)
    siswa_id = models.PositiveIntegerField()

    class Meta:
        managed = False
        db_table = 'laporan_orang_tua'
        unique_together = (('laporan', 'nama_ortu'),)


class Off(models.Model):
    user = models.OneToOneField(
        Users, models.DO_NOTHING, db_column='user_id'
    )
    no_hp = models.CharField(max_length=20, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'off'


class OrangTuaSiswa(models.Model):
    users = models.ForeignKey(
        Off, models.DO_NOTHING, db_column='users_id'
    )
    siswa = models.ForeignKey(
        Siswa, models.DO_NOTHING, db_column='siswa_id'
    )

    class Meta:
        managed = False
        db_table = 'orang_tua_siswa'
        unique_together = (('users', 'siswa'),)
