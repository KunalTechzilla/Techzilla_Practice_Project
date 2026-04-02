from odoo import models, fields, api

class MovieScreen(models.Model):
    _name = 'movie.screen'
    _description = 'Screen'
    _rec_name = 'screen_name'

    screen_name = fields.Char(string='Screen Name', required=True)
    total_seats = fields.Integer(string='Total Seats', required=True)
    movie_id = fields.Many2one('movie.movie', string='Movie', required=True)
    show_time = fields.Datetime(string='Show Time', required=True)
    price = fields.Float(string='Ticket Price', required=True)
    ticket_ids = fields.One2many('movie.ticket', 'screen_id', string='Tickets')

    def action_view_tickets(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Tickets',
            'res_model': 'movie.ticket',
            'view_mode': 'list,form',
            'domain': [('screen_id', '=', self.id)],
            'context': {'default_screen_id': self.id},
        }