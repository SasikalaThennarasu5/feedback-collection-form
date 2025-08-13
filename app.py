from flask import Flask, render_template, flash, redirect, url_for
from forms import FeedbackForm

app = Flask(__name__)
app.secret_key = "supersecretkey"  # Needed for CSRF and flashing messages

@app.route("/")
def home():
    return redirect(url_for("feedback"))

@app.route("/feedback", methods=["GET", "POST"])
def feedback():
    form = FeedbackForm()
    if form.validate_on_submit():
        flash(f"Thank you {form.name.data}, your feedback has been received!", "success")
        return redirect(url_for("feedback"))
    return render_template("feedback.html", form=form)

if __name__ == "__main__":
    app.run(debug=True)
