"""Detecta choques de horario entre materias."""
def a_minutos(h):
    hh,mm=map(int,h.split(":")); return hh*60+mm
def hay_choque(a,b):
    return a["dia"]==b["dia"] and a_minutos(a["inicio"])<a_minutos(b["fin"]) and a_minutos(b["inicio"])<a_minutos(a["fin"])
def choques(materias):
    return [(a["nombre"],b["nombre"]) for i,a in enumerate(materias) for b in materias[i+1:] if hay_choque(a,b)]
if __name__=="__main__":
    ms=[{"nombre":"Cálculo","dia":"Lunes","inicio":"07:00","fin":"09:00"},{"nombre":"Física","dia":"Lunes","inicio":"08:00","fin":"10:00"}]
    print("Choques:",choques(ms))
