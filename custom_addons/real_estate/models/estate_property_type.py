from odoo import models, fields

class EstatePropertyType(models.Model):
    _name = 'estate.property.type'
    _description = 'Tipo de Propiedad'
    
    name = fields.Char(string='Nombre', required=True)

    _name_unique = models.Constraint(
        "unique(name)",
        "The property type name must be unique.",
    )

    