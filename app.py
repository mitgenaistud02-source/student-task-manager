from flask import Flask, render_template
import os

app = Flask("my-website", template_folder=os.path.join(os.path.dirname(__file__), 'templates'), static_folder=os.path.join(os.path.dirname(__file__), 'static'))

@app.route("/plot")
def plot():
    import yfinance as yf
    from bokeh.plotting import figure, show, output_file
    from bokeh.embed import components
    from bokeh.resources import CDN
    import datetime 

    stock = "MSFT"
    start = datetime.datetime(2026,6,1)
    end = datetime.datetime(2026,6,30)

    df = yf.download(stock, start, end)

    df.columns = df.columns.droplevel(1)

    inc = df.Close > df.Open
    dec = df.Close < df.Open

    p = figure(
        x_axis_label='datetime',
        x_axis_type='datetime',
        width=1500,
        height=700, 
        sizing_mode="stretch_width"
    )

    p.title = "Candlestick Chart"
    p.grid.grid_line_alpha= 0.6

    hours_12 = 12 * 60 * 60 * 1000

    p.segment(df.index, df.High, df.index, df.Low, color="Black")

    p.rect(
        df.index[inc],
        (df.Open[inc] + df.Close[inc]) / 2,
        hours_12,
        abs(df.Open[inc] - df.Close[inc]),
        fill_color= "green",
        line_color= "black"   
    )

    p.rect(
        df.index[dec],
        (df.Open[dec] + df.Close[dec]) / 2,
        hours_12,
        abs(df.Open[dec] - df.Close[dec]),
        fill_color= "red",
        line_color= "black"   
    )

    script1 , div1 = components(p)
    cdn_js = CDN.js_files[0]
    # cdn_css = CDN.css_files[0]

    return render_template("plot.html", script1 = script1, div1 = div1, cdn_js = cdn_js)
    
    

@app.route("/")
def home():
    return render_template("index.html")

@app.route('/about')
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(debug = True)