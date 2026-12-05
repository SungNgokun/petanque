from django import forms
from .models import Registration

class RegistrationForm(forms.ModelForm):
    class Meta:
        model = Registration
        fields = ['team_name', 'phone', 'player1', 'player2']
        labels = {
            'team_name': 'ชื่อทีม',
            'phone': 'เบอร์ติดต่อ (หัวหน้าทีม)',
            'player1': 'นักกีฬาคนที่ 1 (หัวหน้าทีม)',
            'player2': 'นักกีฬาคนที่ 2',
        }
        widgets = {
            'team_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'เช่น ทีมลูกเหล็กทอง'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'เช่น 0812345678',
                'inputmode': 'tel'
            }),
            'player1': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'ชื่อในวงการกีฬา หรือ ชื่อเล่น'
            }),
            'player2': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'ชื่อในวงการกีฬา หรือ ชื่อเล่น'
            }),
        }

    def clean_phone(self):
        phone = self.cleaned_data.get('phone', '').strip()
        # ตัดช่องว่างกับขีดออก แล้วเช็คว่าเป็นตัวเลข 9-10 ตัว
        phone_clean = phone.replace('-', '').replace(' ', '')
        if not phone_clean.isdigit() or len(phone_clean) < 9:
            raise forms.ValidationError('กรุณากรอกเบอร์โทรให้ถูกต้อง เช่น 0812345678')
        return phone_clean