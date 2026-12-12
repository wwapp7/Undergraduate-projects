import customtkinter as ctk
import requests
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

from chart import draw_chart, draw_message

API_URL = 'https://api.nbp.pl/api/exchangerates/rates/A/{}/last/{}?format=json'
QUOTES_COUNT = 100
CURRENCIES = ['USD', 'EUR', 'GBP', 'CZK', 'AUD', 'HUF']

DEFAULT_MIN_EXTREMES = 4
MIN_EXTREMES_FROM, MIN_EXTREMES_TO = 3, 12


def fetch_rates(currency, count=QUOTES_COUNT):
    response = requests.get(API_URL.format(currency, count), timeout=10)
    response.raise_for_status()
    rates = response.json()['rates']
    return [r['effectiveDate'] for r in rates], [r['mid'] for r in rates]


class CurrencyTrendChecker:

    def __init__(self):
        ctk.set_default_color_theme('dark-blue')

        self.root = ctk.CTk()
        self.root.geometry('1000x1000')
        self.root.title('Currency trend checker')

        self.currency = CURRENCIES[0]
        self.dates, self.values = [], []
        self.min_extremes = DEFAULT_MIN_EXTREMES

        self.upper_frame = ctk.CTkFrame(master=self.root, fg_color='white')
        self.upper_frame.pack(pady=(20, 10), padx=60, fill='both', expand=True)

        self.fig = Figure(dpi=100)
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.upper_frame)
        self.canvas.get_tk_widget().pack(fill='both', expand=True, padx=10, pady=10)

        self.bottom_frame = ctk.CTkFrame(master=self.root, fg_color='transparent')
        self.bottom_frame.pack(pady=(10, 20), padx=60, fill='x')
        self.bottom_frame.grid_columnconfigure((0, 1), weight=1)

        ctk.CTkLabel(master=self.bottom_frame, text='Wybierz walutę').grid(row=0, column=0, pady=(0, 6))
        self.choice = ctk.StringVar(value=self.currency)
        self.currency_choice = ctk.CTkOptionMenu(master=self.bottom_frame, variable=self.choice,
                                                 values=CURRENCIES, command=self.load_currency)
        self.currency_choice.grid(row=1, column=0)

        self.min_extremes_label = ctk.CTkLabel(master=self.bottom_frame, text='')
        self.min_extremes_label.grid(row=0, column=1, pady=(0, 6))
        self.min_extremes_slider = ctk.CTkSlider(master=self.bottom_frame,
                                                 from_=MIN_EXTREMES_FROM, to=MIN_EXTREMES_TO,
                                                 number_of_steps=MIN_EXTREMES_TO - MIN_EXTREMES_FROM,
                                                 command=self.on_min_extremes_change)
        self.min_extremes_slider.set(self.min_extremes)
        self.min_extremes_slider.grid(row=1, column=1)
        self.update_min_extremes_label()

        self.load_currency(self.currency)

    def run(self):
        self.root.mainloop()

    def update_min_extremes_label(self):
        self.min_extremes_label.configure(
            text='Minimalna liczba górek i dołków w trendzie: {}'.format(self.min_extremes))

    def load_currency(self, currency):
        self.currency = currency
        try:
            self.dates, self.values = fetch_rates(currency)
        except (requests.RequestException, KeyError, ValueError) as error:
            self.dates, self.values = [], []
            draw_message(self.fig, 'Nie udało się pobrać kursu {}:\n{}'.format(currency, error))
            self.canvas.draw()
            return
        self.redraw()

    def on_min_extremes_change(self, value):
        value = int(round(value))
        if value == self.min_extremes:
            return
        self.min_extremes = value
        self.update_min_extremes_label()
        if self.values:
            self.redraw()

    def redraw(self):
        draw_chart(self.fig, self.currency, self.dates, self.values, self.min_extremes)
        self.canvas.draw()


if __name__ == '__main__':
    CurrencyTrendChecker().run()
