
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('iot', '0002_smartjournalactivity_perangkat_id_and_more'),
        ('jurnal', '0001_initial'),
    ]

    operations = [
        migrations.AlterModelOptions(
            name='smartjournalactivity',
            options={'ordering': ['waktu']},
        ),

        migrations.AddField(
            model_name='smartjournalactivity',
            name='kelas_id',
            field=models.PositiveIntegerField(
                db_index=True,
                blank=True,
                null=True
            ),
        ),

        migrations.AddField(
            model_name='smartjournalactivity',
            name='mapel_id',
            field=models.PositiveIntegerField(
                db_index=True,
                blank=True,
                null=True
            ),
        ),

        migrations.CreateModel(
            name='SmartJournalSession',
            fields=[
                (
                    'id',
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name='ID'
                    )
                ),
                (
                    'guru_id',
                    models.PositiveIntegerField(db_index=True)
                ),
                (
                    'kelas_id',
                    models.PositiveIntegerField(db_index=True)
                ),
                (
                    'mapel_id',
                    models.PositiveIntegerField(db_index=True)
                ),
                (
                    'perangkat_id',
                    models.CharField(
                        default='VIRTUAL-001',
                        max_length=50
                    )
                ),
                (
                    'status',
                    models.CharField(
                        choices=[
                            ('berlangsung', 'Berlangsung'),
                            ('selesai', 'Selesai')
                        ],
                        default='berlangsung',
                        max_length=20
                    )
                ),
                (
                    'mulai_pada',
                    models.DateTimeField(auto_now_add=True)
                ),
                (
                    'selesai_pada',
                    models.DateTimeField(
                        blank=True,
                        null=True
                    )
                ),
            ],
            options={
                'db_table': 'iot_smart_journal_session',
                'ordering': ['-mulai_pada'],
            },
        ),

        migrations.AddField(
            model_name='smartjournalactivity',
            name='sesi',
            field=models.ForeignKey(
                blank=True,
                null=True,
                db_column='sesi_id',
                on_delete=django.db.models.deletion.SET_NULL,
                related_name='aktivitas',
                to='iot.smartjournalsession'
            ),
        ),
    ]
