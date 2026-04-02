from odoo import http
from odoo.http import request


class MovieTheatre(http.Controller):


    @http.route('/movies', type='http', auth='public', website=True)
    def movie_list(self):
        movies = request.env['movie.movie'].sudo().search([])
        return request.render('movie_theatre.movie_list_template', {
            'movies': movies,
        })


    @http.route('/movie/booking/<int:movie_id>', type='http', auth='public', website=True, methods=['GET', 'POST'])
    def movie_booking(self, movie_id, **kwargs):
        movie = request.env['movie.movie'].sudo().browse(movie_id)

        if not movie.exists():
            return request.not_found()

        if request.httprequest.method == 'POST':

            name = (kwargs.get('name') or '').strip()
            mobile = (kwargs.get('mobile') or '').strip()
            email = (kwargs.get('email') or '').strip()
            num_tickets = int(kwargs.get('num_tickets') or 1)


            if not name or not mobile:
                return request.render('movie_theatre.booking_error', {
                    'error': 'Name and Mobile are required!'
                })


            screen = movie.screen_ids[:1]
            if not screen:
                return request.render('movie_theatre.booking_error', {
                    'error': 'No screen available'
                })


            customer = request.env['movie.customer'].sudo().search([
                ('mobile', '=', mobile)
            ], limit=1)

            if not customer:
                customer = request.env['movie.customer'].sudo().create({
                    'name': name,
                    'mobile': mobile,
                    'email': email,
                })


            ticket = request.env['movie.ticket'].sudo().create({
                'movie_id': movie.id,
                'screen_id': screen.id,
                'customer_id': customer.id,
                'number_of_tickets': num_tickets,
                'state': 'draft',
            })

            return request.render('movie_theatre.booking_success', {
                'ticket': ticket,
            })

        return request.render('movie_theatre.booking_form', {
            'movie': movie,
        })


    @http.route('/movie/pay/<int:ticket_id>', type='http', auth='public', website=True)
    def pay_ticket(self, ticket_id):
        ticket = request.env['movie.ticket'].sudo().browse(ticket_id)

        if not ticket.exists():
            return request.not_found()


        ticket.state = 'paid'

        return request.render('movie_theatre.payment_success', {
            'ticket': ticket
        })

    @http.route('/movie/cancel/<int:ticket_id>', type='http', auth='public', website=True)
    def cancel_ticket(self, ticket_id):
        ticket = request.env['movie.ticket'].sudo().browse(ticket_id)

        if not ticket.exists():
            return request.not_found()

        if ticket.state != 'draft':
            return request.redirect('/movies')

        ticket.state = 'cancelled'

        return request.render('movie_theatre.cancel_success', {
            'ticket': ticket
        })