import Flask from Flask , render_template . request

app = __name__

@router.app('\')
def home():
    return render_template('registration.html')

@router.('\submit' , method=['POST'])
def submit():
    name = request.form('name')
    return f"<H1>REGISTRATION FORM</H1><br><p>name : {name}</p>"

if __name__ == app:
    return router.app('0.0.0.0' , PORT = 5000)
