from django.http import HttpResponse
from openpyxl import Workbook
from django.views.generic import ListView
from salidas.models import Salidas

class ListaSalidasView(ListView):
    model = Salidas
    template_name = 'reporte_salida.html'
    context_object_name = 'salidas'
    paginate_by = 50

    def get_queryset(self):
        return Salidas.objects.prefetch_related('detallessalida_set__idLibro')

    def get(self, request, *args, **kwargs):
        # Si se detecta exportación a Excel
        if 'export_excel' in request.GET:
            salidas = self.get_queryset()
            return self.export_to_excel(salidas)
        return super().get(request, *args, **kwargs)

    def export_to_excel(self, salidas):
        # Crear un nuevo archivo de Excel
        workbook = Workbook()
        worksheet = workbook.active
        worksheet.title = "Reporte de Salidas"

        # Encabezados
        headers = [
            "Folio", "Origen", "Destino", "Titulo del Libro",
            "Clave", "Grado", "Cantidad", "Última Actualización", "Ciclo Escolar"
        ]
        for col_num, header in enumerate(headers, 1):
            worksheet.cell(row=1, column=col_num, value=header)

        # Rellenar los datos
        row_num = 2
        for salida in salidas:
            for detalle in salida.detallessalida_set.all():
                worksheet.cell(row=row_num, column=1, value=salida.folioSalida)
                worksheet.cell(row=row_num, column=2, value=salida.claveCtOrigen)
                worksheet.cell(row=row_num, column=3, value=salida.claveCtDestino)
                worksheet.cell(row=row_num, column=4, value=detalle.idLibro.tituloLibro)
                worksheet.cell(row=row_num, column=5, value=detalle.idLibro.claveLibro)
                worksheet.cell(row=row_num, column=6, value=detalle.idLibro.gradoLibro)
                worksheet.cell(row=row_num, column=7, value=detalle.cantidad)
                worksheet.cell(row=row_num, column=8, value=salida.updatedSalida.strftime('%Y-%m-%d') if salida.updatedSalida else '')
                worksheet.cell(row=row_num, column=9, value=salida.clicloEscolarSalida)
                row_num += 1

        # Configurar la respuesta HTTP para el archivo Excel
        response = HttpResponse(
            content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
        )
        response['Content-Disposition'] = 'attachment; filename="reporte_salidas.xlsx"'
        workbook.save(response)
        return response
