from django.shortcuts import render, redirect
from django.utils import timezone
from .forms import CalculatorForm

HISTORY = []

def calculator_view(request):
    form = CalculatorForm()
    return render(request, 'calculator.html', {'form': form})

def calculate(request):
    if request.method == 'POST':
        form = CalculatorForm(request.POST)
        result = None
        error = None
        if form.is_valid():
            n1 = form.cleaned_data['number1']
            op = form.cleaned_data['operation']
            n2 = form.cleaned_data.get('number2')
            try:
                if op == '+':
                    result = n1 + n2
                elif op == '-':
                    result = n1 - n2
                elif op == '*':
                    result = n1 * n2
                elif op == '/':
                    if n2 == 0:
                        raise ZeroDivisionError
                    result = n1 / n2
                elif op == '^':
                    result = n1 ** n2
                elif op == '√':
                    if n1 < 0:
                        raise ValueError("Нельзя извлечь корень из отрицательного числа")
                    result = n1 ** 0.5
                HISTORY.insert(0, {
                    'n1': n1,
                    'op': op,
                    'n2': n2 if op != '√' else '',
                    'result': result,
                    'time': timezone.now().strftime('%Y-%m-%d %H:%M:%S')
                })
                HISTORY[:] = HISTORY[:10]
            except ZeroDivisionError:
                error = 'Ошибка: деление на ноль!'
            except ValueError as e:
                error = f'Ошибка: {e}'
        else:
            error = 'Некорректный ввод данных.'
        return render(request, 'calculator.html', {'form': form, 'result': result, 'error': error})
    return redirect('calculator')

def history_view(request):
    return render(request, 'history.html', {'history': HISTORY})

def clear_history(request):
    HISTORY.clear()
    return redirect('history')
