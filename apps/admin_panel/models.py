from django.db import models

# Create your models here.


class Announcement(models.Model):
    text = models.CharField(max_length=300, verbose_name='ข้อความประกาศ', default='ยินดีต้อนรับสู่การแข่งขันเปตอง')
    is_active = models.BooleanField(default=True, verbose_name='แสดงข้อความนี้')
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.text

    class Meta:
        verbose_name = 'ประกาศวิ่งด้านล่าง'
        verbose_name_plural = 'ประกาศวิ่งด้านล่าง'