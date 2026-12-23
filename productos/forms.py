from django import forms
from .models import Categoria, Producto

#vamos a crear el formulario de categoria primero, entonces
#nos toca crear una clase
#Modesls vs. .ModelForm, estamos creando un formulario exclusivamente para un modelo
#la diferencia es esa, en uno se está creando un modelo
#en el formulario, se crea el detalle de ese modelo

class CategoriaForm (forms.ModelForm):
    class Meta: #Esta clase Meta es una funcion interna de Django para saber de qué modelo se va a crear el formulario que estamos instanciando
        model = Categoria
        fields = ['nombre']

        def clean_nombre(self):
            return self.cleaned_data['nombre'].strip()


class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['codigo', 'nombre', 'descripcion', 'categoria']

        #Como pedimos que la categoria  fuera obligatoria
    #hay que crear unaf uncion init, se usa para que el formulario antes de cargar, tenga unos valores predefinidos
    #En este caso lo vamos a utilizar unicamente para categoria

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        #en la siguiente linea se está referenciando a la categoria y se le dice que si está vacía pues arrroje un mensajito de "seleccione categoria"
        self.fields['categoria'].empty_labels = 'Seleccione una categoria'
        


    def clean_codigo(self):
        return self.cleaned_data['codigo'].strip()



