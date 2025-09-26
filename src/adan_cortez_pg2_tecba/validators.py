import re

class ValidadorBase:
    def validar_solo_numeros(self, valor: str) -> bool:
        return valor.isdigit()

    def validar_solo_letras(self, valor: str) -> bool:
        return valor.isalpha()

    def validar_alfanumerico(self, valor: str) -> bool:
        return valor.isalnum()


class ValidadorDatosPersonales(ValidadorBase):
    def validar_edad(self, edad: str) -> bool:
        return self.validar_solo_numeros(edad) and 0 < int(edad) < 120

    def validar_nombre(self, nombre: str) -> bool:
        return all(palabra.isalpha() for palabra in nombre.split())

    def validar_documento_identidad(self, doc: str) -> bool:
        return self.validar_alfanumerico(doc)


class ValidadorDatosContacto(ValidadorBase):
    def validar_email(self, email: str) -> bool:
        return re.match(r"[^@]+@[^@]+\.[^@]+", email) is not None

    def validar_celular(self, celular: str) -> bool:
        return self.validar_solo_numeros(celular) and len(celular) >= 7

    def validar_direccion(self, direccion: str) -> bool:
        return bool(direccion.strip())
