# -*- coding: utf-8 -*-
{
    'name': "Bravilo AI Connector",
    'summary': """
        Conecta tu CRM e Inventario con Agentes de Inteligencia Artificial (Bravilo).
        Responde automáticamente por WhatsApp y Web.
    """,
    'description': """
        Bravilo AI Connector para Odoo
        ====================================================
        
        Este módulo oficial conecta tu instancia de Odoo con la plataforma Bravilo.
        Permite a tus agentes de Inteligencia Artificial acceder de manera segura a:
        
        *   **CRM:** Crear leads automáticamente desde conversaciones de chat.
        *   **Inventario:** Consultar stock disponible en tiempo real para responder a clientes.
        *   **Ventas:** Generar presupuestos automáticos (próximamente).
        
        Características Principales:
        ----------------------------
        *   Integración Plug & Play con Bravilo SaaS.
        *   Seguridad mediante API Keys nativas de Odoo.
        *   Documentación integrada para la configuración.
        *   Compatible totalmente con Odoo 18 Edición Community y Enterprise.
        
        ¿Qué es Bravilo?
        ----------------
        Bravilo es una plataforma que permite crear agentes de IA autónomos que atienden
        a tus clientes las 24 horas por WhatsApp, Instagram y tu Sitio Web, conectados
        directamente a los datos de tu negocio.
    """,
    'author': "Bravilo Inc.",
    'website': "https://www.braviloai.com",
    'category': 'Sales/CRM',
    'version': '18.0.1.0.0',
    'license': 'OPL-1',  # Odoo Proprietary License v1.0
    'price': 49.00,
    'currency': 'USD',
    'support': 'lucho@bravilo.com',

    # Dependencias: Módulos necesarios para que este funcione
    'depends': ['base', 'crm', 'sale_management', 'stock'],

    # Vistas y Datos: Archivos XML a cargar
    'data': [
        # 'security/ir.model.access.csv', # Descomentar si agregamos modelos propios
        # 'views/views.xml',             # Menú de configuración (opcional)
    ],

    # Archivos estáticos
    'images': [
        'static/description/banner.png', # Banner principal en la tienda (debe ser 800x400 aprox)
        'static/description/icon.png',   # Icono del módulo
    ],

    'installable': True,
    'application': True,
    'auto_install': False,
}
