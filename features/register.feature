
Feature: Registro de usuario en Askomdch
    Como nuevo usuario
    Quiero poder registrarme en la tienda
    Para poder iniciar sesion y comprar productos

Scenario: Registro exitoso con un nuevo correo electronico
    Given que estoy en una pagina de cuentas
    When ingreso un nombre valido
    And ingreso un correo electronico unico
    And ingreso una contraseña valida
    And hago clic en el boton de registrarme
    Then deberia cargar la pagina de perfil