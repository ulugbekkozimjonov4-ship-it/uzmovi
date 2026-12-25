from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("uzmoviy", "0017_reklama"),
    ]

    operations = [
        migrations.AddField(
            model_name="reklama",
            name="video",
            field=models.FileField(blank=True, null=True, upload_to="reklama/video"),
        ),
        migrations.AlterField(
            model_name="reklama",
            name="rasm",
            field=models.ImageField(blank=True, null=True, upload_to="reklama"),
        ),
    ]
