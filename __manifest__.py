# -*- coding: utf-8 -*-
{
    'name': 'POS - Relocate Dine In Button',
    'version': '19.0.1.0.0',
    'category': 'Point of Sale',
    'summary': 'Moves the Dine In (Preset) button to a full-width horizontal position below the control buttons',
    'description': """
        This module relocates the Preset button (Dine In / Direct Sale)
        from the inline control buttons row — where it gets truncated —
        to a full-width horizontal button placed between the control
        buttons and the numpad for better visibility and usability.
    """,
    'author': 'Luis',
    'license': 'LGPL-3',

    # Dependencias: los módulos que DEBEN estar instalados antes que este.
    # - point_of_sale: porque estamos modificando sus templates OWL
    # - pos_restaurant: porque el botón "Dine In" solo aparece en modo restaurante
    'depends': ['point_of_sale', 'pos_restaurant'],

    # Assets: archivos frontend (JS, CSS, XML) que Odoo debe cargar.
    # 'point_of_sale._assets_pos' es el bundle específico del POS.
    # Todo lo que pongas aquí se carga cuando el usuario abre el POS.
    'assets': {
        'point_of_sale._assets_pos': [
            'pos_preset_relocate_dinein/static/src/xml/control_buttons.xml',
            'pos_preset_relocate_dinein/static/src/css/preset_button.css',
        ],
    },

    # No tenemos archivos 'data' (vistas XML del backend) porque
    # este módulo no modifica nada del panel de administración,
    # solo la interfaz del POS.

    'installable': True,
    'auto_install': False,
    'images': ['static/description/banner.png'],
}
