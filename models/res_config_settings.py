# -*- coding: utf-8 -*-
from odoo import fields, models

class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    pos_order_filter = fields.Selection(
        related='pos_config_id.pos_order_filter',
        readonly=False,
        string="Filtro Lista de Órdenes (POS)"
    )