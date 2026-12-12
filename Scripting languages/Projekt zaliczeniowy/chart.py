from datetime import datetime

import matplotlib.dates as mdates

from trend import analyze_trend

LINE_COLOR = '#1f4e79'
TREND_STYLE = {
    'uptrend': ('#2e8b57', 'Początek trendu wzrostowego', 'wzrostowym'),
    'downtrend': ('#c0392b', 'Początek trendu spadkowego', 'spadkowym'),
}


def draw_chart(fig, currency, dates, values, min_extremes):
    trend, start = analyze_trend(values, min_extremes)

    fig.clear()
    ax = fig.add_subplot()
    x = [datetime.strptime(d, '%Y-%m-%d').date() for d in dates]

    ax.plot(x, values, color=LINE_COLOR, linewidth=1.8, solid_joinstyle='round',
            solid_capstyle='round', antialiased=True)
    ax.plot(x[-1], values[-1], 'o', color=LINE_COLOR, markersize=5)

    if trend is None:
        message = '{} aktualnie nie znajduje się w żadnym trendzie'.format(currency)
    else:
        color, label, name = TREND_STYLE[trend]
        message = '{} znajduje się w trendzie {} od {}'.format(currency, name, dates[start])
        ax.axvline(x=x[start], color=color, linestyle='--', linewidth=1.5, label=label)
        ax.axvspan(x[start], x[-1], color=color, alpha=0.08)
        ax.legend(loc='upper left', frameon=False)

    locator = mdates.AutoDateLocator()
    ax.xaxis.set_major_locator(locator)
    ax.xaxis.set_major_formatter(mdates.ConciseDateFormatter(locator))
    ax.grid(True, color='#e5e5e5', linewidth=0.8)
    ax.set_axisbelow(True)
    for side in ('top', 'right'):
        ax.spines[side].set_visible(False)
    ax.margins(x=0.01)

    ax.set_title('Kurs {}/PLN – ostatnie {} notowań NBP'.format(currency, len(values)),
                 fontsize=13, pad=12)
    ax.set_ylabel('PLN')
    fig.text(0.5, 0.02, message, ha='center', fontsize=11)
    fig.subplots_adjust(left=0.1, right=0.97, top=0.9, bottom=0.14)


def draw_message(fig, message):
    fig.clear()
    fig.text(0.5, 0.5, message, ha='center', va='center', wrap=True)
