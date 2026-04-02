from odoo import models, fields, api


class Movie(models.Model):
    _name = 'movie.movie'
    _description = 'Movie'
    _rec_name = 'movie_name'


    movie_name = fields.Char(string='Movie Name', required=True)
    language = fields.Char(string='Language')
    duration = fields.Integer(string='Duration (minutes)')
    release_date = fields.Date(string='Release Date')


    ticket_ids = fields.One2many(
        'movie.ticket',
        'movie_id',
        string='Tickets'
    )

    screen_ids = fields.One2many(
        'movie.screen',
        'movie_id',
        string='Screens'
    )


    ticket_count = fields.Integer(
        string='Tickets',
        compute='_compute_ticket_count'
    )


    def _compute_ticket_count(self):
        for rec in self:
            rec.ticket_count = len(rec.ticket_ids)


    def action_open_website_booking(self):

        self.ensure_one()

        return {
            'type': 'ir.actions.act_url',
            'url': '/movie/booking/%s' % self.id,
            'target': 'new',
        }