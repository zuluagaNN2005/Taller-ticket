class Ticket:
    PRIORIDADES = ("BAJA", "MEDIA", "ALTA")
    ESTADOS = ("ABIERTO", "EN_PROGRESO", "CERRADO")

    def __init__(self, id, usuario_id, titulo, descripcion="", prioridad="MEDIA", estado="ABIERTO"):
        self.id = id
        self.usuario_id = usuario_id
        self.titulo = titulo
        self.descripcion = descripcion
        self.prioridad = prioridad
        self.estado = estado

    def __str__(self):
        return f"[{self.id}] {self.titulo} ({self.estado})"
