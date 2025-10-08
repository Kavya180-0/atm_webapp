from flask import Flask, render_template, request

app = Flask(__name__)

accounts = {}
@app.route('/')
def home():
    
    return render_template('home.html',accounts=accounts)

@app.route('/create', methods = ['POST', 'GET'])
def create():
    
    if request.method == 'POST':
        acc_no = request.form.get('acc_no')
        balance = int(request.form.get('balance'))
        name = request.form.get('name')
        
        if len(acc_no) <= 13 and len(acc_no) >= 10:
            accounts[acc_no] = {'name':name, 'balance':balance}
            msg = "Accounted created"
            msg_type = 'success'
        
        else:
            msg = "Invalid Account number"
            msg_type = 'error'
            
        return render_template('create.html', message = msg, msg_type = msg_type )
    
    return render_template('create.html')
@app.route('/balance', methods=['GET', 'POST'])
def balance():
    if request.method == 'POST':
        acc_no = request.form.get('acc_no')
        if acc_no in accounts:
            account=accounts[acc_no]
            return render_template('balance.html',account=account)
        else:
            msg = "Account not found"
            msg_type='error'
            return render_template('balance.html',message=msg,msg_type=msg_type)


    return render_template('balance.html')
@app.route('/update',methods=['GET','POST'])
def update():
    if request.method =='POST':
        acc_no=request.form.get('acc_no')
        amount=int(request.form.get('amount'))
        action=request.form.get('action')
        if acc_no in accounts:
            if action =='deposit':
                accounts[acc_no]['balance']+=amount
                msg="Account deposited"
                msg_type='success'
            if action =='withdraw':
                accounts[acc_no]['balance']-=amount
                msg="Account withdraw"
                msg_type='success'
        else:
            msg="Account does not exist"
            msg_type='error'
        return render_template('update.html',msg=msg,msg_type=msg_type)    
    return render_template('update.html')
@app.route('/delete',methods=['GET','POST'])
def delete():
    if request.method =='POST':
        acc_no=request.form.get('acc_no')
        if acc_no in accounts:
            accounts.pop(acc_no)
            msg="Account deleted sucessfully"
            msg_type='success'
        else:
            msg="Account does not exist"
            msg_type='error'
        return render_template('delete.html',msg=msg,msg_type=msg_type)
    return render_template('delete.html')

if __name__ == '__main__':
    app.run(debug = True, port = 5007)
    