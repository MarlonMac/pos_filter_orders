# -*- coding: utf-8 -*-
from odoo import fields, models

class PosConfig(models.Model):
    _inherit = 'pos.config'

    pos_order_filter = fields.Selection([
        ('all', 'Ver Todo'),
        ('confirmed', 'Solo Confirmadas'),
        ('to_invoice', 'Por Facturar')
    ], string="Filtro Inicial (Por Defecto)", default='all', 
       help="Este filtro se seleccionará automáticamente al abrir la pantalla, pero el cajero podrá cambiarlo.")