from django.db import models

class Registration(models.Model):
    STATUS_CHOICES = [
        ('PENDING', '1. Pending - Waiting for Admin Approval'),
        ('APPROVED', '2. Approved - Waiting for Payment'),
        ('SLIP_SUBMITTED', '3. Slip Submitted - Waiting for Verification'),
        ('COMPLETED', '4. Completed - Waiting for Draw'),
    ]

    team_name = models.CharField(max_length=100, verbose_name='Team Name')
    phone = models.CharField(max_length=20, verbose_name='Phone Number')

    player1 = models.CharField(max_length=100, verbose_name='Player 1 (Team Leader)')
    player2 = models.CharField(max_length=100, verbose_name='Player 2')

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='PENDING',
        verbose_name='Registration Status'
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Registered At')

    def __str__(self):
        return f"{self.team_name} ({self.status})"

    # ===== ต้องอยู่ตรงนี้ ใต้ class Registration เยื้อง 4 ช่อง =====
    @property
    def status_thai(self):
        # """แปลสถานะให้คนทั่วไปเห็นเป็นภาษาไทย"""
        mapping = {
            'PENDING': 'รออนุมัติ',
            'APPROVED': 'ส่งสลิปชำระเงิน',
            'SLIP_SUBMITTED': 'รอตรวจสอบสลิป',
            'COMPLETED': 'รอจับสลาก',
        }
        return mapping.get(self.status, self.status)

    @property
    def status_color(self):
        # """สีของแต่ละสถานะ"""
        mapping = {
            'PENDING': '#E8C87E',        # เหลืองทอง - รออนุมัติ
            'APPROVED': '#FF9E7A',       # ส้ม - รอจ่ายเงิน
            'SLIP_SUBMITTED': '#7EC8FF', # ฟ้า - รอตรวจสลิป
            'COMPLETED': '#7ED492',      # เขียว - รอจับสลาก
        }
        return mapping.get(self.status, '#A8B8A8')

    class Meta:
        verbose_name = 'Registration'
        verbose_name_plural = 'Registrations'
        ordering = ['-created_at']

class Payment(models.Model):
    PAYMENT_STATUS_CHOICES = [
        ('PENDING', 'Pending Verification'),
        ('VERIFIED', 'Verified'),
        ('REJECTED', 'Rejected - Invalid Slip'),
    ]

    registration = models.OneToOneField(
        Registration,
        on_delete=models.CASCADE,
        related_name='payment',
        verbose_name='Registration'
    )
    slip = models.ImageField(upload_to='slips/', verbose_name='Payment Slip')
    status = models.CharField(
        max_length=20,
        choices=PAYMENT_STATUS_CHOICES,
        default='PENDING',
        verbose_name='Payment Status'
    )
    verified_at = models.DateTimeField(null=True, blank=True, verbose_name='Verified At')

    def __str__(self):
        return f"Payment for {self.registration.team_name}"

    class Meta:
        verbose_name = 'Payment'
        verbose_name_plural = 'Payments'