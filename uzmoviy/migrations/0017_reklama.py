from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("uzmoviy", "0016_remove_multfilmswiper_aktyorlar_and_more"),
    ]

    operations = [
        migrations.CreateModel(
            name="Reklama",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                ("rasm", models.ImageField(upload_to="reklama")),
                ("nomi", models.CharField(max_length=200)),
                ("havola", models.URLField(blank=True)),
                ("tartib", models.PositiveIntegerField(default=1)),
                ("faol", models.BooleanField(default=True)),
            ],
            options={
                "verbose_name": "Reklama",
                "verbose_name_plural": "Reklamalar",
                "ordering": ("tartib", "-id"),
            },
        ),
    ]
