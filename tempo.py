from datetime import datetime, timedelta

DIAS_SEMANA = ["Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo"]

def horasParaMinutos(horas, minutos=0):
    return horas*60 + minutos

def formatarMinutos(minutos):
    return f"{minutos//60}h{minutos%60:02d}"

def dataParaDado(data):
    return datetime.strptime(data, "%d/%m/%Y")

def formatarDado(dado):
    return dado.strftime('%d/%m/%Y')