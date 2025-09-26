from .validators import ValidadorDatosPersonales, ValidadorDatosContacto

class Persona:
    def __init__(self, nombre, edad, documento, email, celular, direccion):
        self.nombre = nombre
        self.edad = edad
        self.documento = documento
        self.email = email
        self.celular = celular
        self.direccion = direccion

    def __repr__(self):
        return f"Persona({self.nombre}, {self.edad}, {self.documento}, {self.email}, {self.celular}, {self.direccion})"

    @classmethod
    def builder(cls):
        return Persona.Builder()

    class Builder:
        def __init__(self):
            self.val_personal = ValidadorDatosPersonales()
            self.val_contacto = ValidadorDatosContacto()
            self.nombre = None
            self.edad = None
            self.documento = None
            self.email = None
            self.celular = None
            self.direccion = None

        def con_nombre(self, nombre: str):
            if not self.val_personal.validar_nombre(nombre):
                raise ValueError("Nombre inválido")
            self.nombre = nombre
            return self

        def con_edad(self, edad: str):
            if not self.val_personal.validar_edad(edad):
                raise ValueError("Edad inválida")
            self.edad = edad
            return self

        def con_documento(self, doc: str):
            if not self.val_personal.validar_documento_identidad(doc):
                raise ValueError("Documento inválido")
            self.documento = doc
            return self

        def con_email(self, email: str):
            if not self.val_contacto.validar_email(email):
                raise ValueError("Email inválido")
            self.email = email
            return self

        def con_celular(self, celular: str):
            if not self.val_contacto.validar_celular(celular):
                raise ValueError("Celular inválido")
            self.celular = celular
            return self

        def con_direccion(self, direccion: str):
            if not self.val_contacto.validar_direccion(direccion):
                raise ValueError("Dirección inválida")
            self.direccion = direccion
            return self

        def build(self):
            return Persona(self.nombre, self.edad, self.documento, self.email, self.celular, self.direccion)
