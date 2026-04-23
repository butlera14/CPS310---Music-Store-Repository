from django.db import migrations, models

class Migration(migrations.Migration):

    dependencies = [
        ('app', '0003_instrumentcategory'),
    ]

    operations = [
        migrations.AddField(
            model_name='product',
            name='category',
            field=models.ForeignKey(
                to='app.instrumentcategory',
                on_delete=models.CASCADE,
                null=True,
                blank=True
            ),
        ),
    ]