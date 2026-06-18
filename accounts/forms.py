from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from .models import UserProfile, YEMEN_CITIES


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, label='البريد الإلكتروني')
    phone_number = forms.CharField(max_length=20, required=False, label='رقم الهاتف')
    city = forms.ChoiceField(choices=YEMEN_CITIES, required=False, label='المدينة')

    class Meta:
        model = UserProfile
        fields = ['username', 'email', 'phone_number', 'city', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = 'اسم المستخدم'
        self.fields['password1'].label = 'كلمة المرور'
        self.fields['password2'].label = 'تأكيد كلمة المرور'


class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['first_name', 'last_name', 'email', 'phone_number', 'whatsapp_number', 'city', 'avatar', 'bio']
        labels = {
            'first_name': 'الاسم الأول',
            'last_name': 'اسم العائلة',
            'email': 'البريد الإلكتروني',
            'phone_number': 'رقم الهاتف',
            'whatsapp_number': 'رقم واتساب',
            'city': 'المدينة',
            'avatar': 'الصورة الشخصية',
            'bio': 'نبذة عنك',
        }