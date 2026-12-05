from django.contrib import admin
from .models import Registration, Payment

@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ['team_name', 'phone', 'player1', 'player2', 'status', 'created_at']
    list_filter = ['status']
    search_fields = ['team_name', 'phone', 'player1', 'player2']
    readonly_fields = ['created_at']
    # ชื่อคอลัมน์ในหน้า List จะเป็นภาษาอังกฤษตาม Model แล้ว
    # ไม่ต้องใส่ภาษาไทยเลย

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['registration', 'status', 'verified_at']
    list_filter = ['status']
    search_fields = ['registration__team_name']