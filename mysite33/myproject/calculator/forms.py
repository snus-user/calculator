from django import forms

OPERATIONS = [
    ('+', 'Сложение'),
    ('-', 'Вычитание'),
    ('*', 'Умножение'),
    ('/', 'Деление'),
    ('^', 'Возведение в степень'),
    ('√', 'Квадратный корень'),
]

class CalculatorForm(forms.Form):
    number1 = forms.FloatField(label='Первое число', required=True)
    operation = forms.ChoiceField(choices=OPERATIONS, label='Операция')
    number2 = forms.FloatField(label='Второе число', required=False)

    def clean(self):
        cleaned = super().clean()
        op = cleaned.get('operation')
        n2 = cleaned.get('number2')
        if op != '√' and n2 is None:
            raise forms.ValidationError('Введите второе число!')
        return cleaned
