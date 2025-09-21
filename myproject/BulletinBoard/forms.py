from django import forms
from django.core.exceptions import ValidationError
from .models import Post, Category, Response, PostCategory

class PostForm(forms.ModelForm):
    categories = forms.ModelMultipleChoiceField(
        queryset=Category.objects.all(),
        widget=forms.CheckboxSelectMultiple,  # или forms.SelectMultiple
        required=False
    )

    class Meta:
        model = Post
        fields = ['title', 'content', 'categories']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 6}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk:
            # Загружаем уже выбранные категории
            self.fields['categories'].initial = self.instance.categories.all()

    def save(self, commit=True):
        post = super().save(commit=False)
        if commit:
            post.save()
            # Сохраняем связи через промежуточную модель
            post.categories.clear()  # Очищаем старые связи
            for category in self.cleaned_data['categories']:
                PostCategory.objects.create(post=post, category=category)
        return post

class ResponseForm(forms.ModelForm):
    class Meta:
        model = Response
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Напишите ваш отклик...'
            })
        }
        labels = {
            'text': 'Ваш отклик'
        }