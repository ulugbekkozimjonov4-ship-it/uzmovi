from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("uzmoviy", "0018_reklama_video_alter_reklama_rasm"),
    ]

    operations = [
        migrations.RemoveField(
            model_name="reklama",
            name="rasm",
        ),
        migrations.AlterField(
            model_name="reklama",
            name="video",
            field=models.FileField(blank=True, null=True, upload_to="reklama/video"),
        ),
    ]
