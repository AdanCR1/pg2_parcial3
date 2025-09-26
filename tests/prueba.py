import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from adan_cortez_pg2_tecba.core import Persona

def main():
    try:
        persona_corporativa = (Persona.builder()
            .con_nombre("David")
            .con_edad("42")
            .con_documento("X8765432Z")
            .con_email("david.chen@compania.com")
            .con_celular("67788899")
            .con_direccion("Paseo de la Castellana 89, 15ºA")
            .build())
        print(persona_corporativa)

    except ValueError as e:
        print("Error de validación:", e)

if __name__ == "__main__":
    main()
