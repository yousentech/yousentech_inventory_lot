from odoo import models, fields, _

class account_move_line(models.Model):
    _inherit = 'account.move.line'

    product_serial_no = fields.Char(string="Serial Number", compute="get_lot_from_stock")

    def get_lot_from_stock(self):
        for line in self:
            select = []
            if line.product_id.tracking in ('serial', 'lot'):
                for l in line.sale_line_ids.move_ids.move_line_ids.filtered(lambda x: x.product_id.id == line.product_id.id):
                    if l.lot_id:
                        select.append(l.lot_id.name)
                if len(select) > 0:
                    line.product_serial_no = select
                else:
                    line.product_serial_no = False 
            else:
                line.product_serial_no = False







                        

