from odoo import models, fields

class EstateProperty(models.Model):
    _name = 'estate.property'
    _description = 'Propiedad Inmobiliaria'
    
    name = fields.Char(string='Título', required=True)
    description = fields.Text(string='Descripción')
    postcode = fields.Char(string='Código Postal')
    date_availability = fields.Date(string='Fecha de Disponibilidad', copy=False, default=lambda self: fields.Date.today())
    expected_price = fields.Float(string='Precio Esperado', required=True)
    selling_price = fields.Float(string='Precio de Venta', readonly=True, copy=False)
    bedrooms = fields.Integer(string='Habitaciones', default=2)
    living_area = fields.Integer(string='Superficie Habitable (m²)')
    facades = fields.Integer(string='Fachadas')
    garage = fields.Boolean(string='Garaje')
    garden = fields.Boolean(string='Jardín')
    garden_area = fields.Integer(string='Superficie del Jardín (m²)')
    garden_orientation = fields.Selection(
        string='Orientación del Jardín',
        selection=[
            ('north', 'Norte'),
            ('south', 'Sur'),
            ('east', 'Este'),
            ('west', 'Oeste'),
        ]
    )
    active = fields.Boolean(string='Activo', default=True)
    state = fields.Selection(
        string='Estado',
        selection=[
            ('new', 'Nuevo'),
            ('offer_received', 'Oferta Recibida'),
            ('offer_accepted', 'Oferta Aceptada'),
            ('sold', 'Vendido'),
            ('canceled', 'Cancelado'),
        ],
        required=True,
        copy=False,
        default='new'
    )
    
    property_type_id = fields.Many2one('estate.property.type', string='Tipo de Propiedad')  

    _expected_price_positive = models.Constraint(
        "CHECK(expected_price > 0)",
        "The expected price must be positive.",
    )
    _selling_price_positive = models.Constraint(
        "CHECK(selling_price >= 0)",
        "The selling price must be non-negative.",
    )