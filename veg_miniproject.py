#mini project for vegetable shop keeper view

#inventeroy
veg = ['tomato','onion','carrot','cabbage','brinjal','laddysfinger','potato','bottelguard','drumstick','leafy vegetables']
quantity = [10,15,5,5,15,10,20,15,10,10]
cost_price=[25,40,15,23,21,24,14,16,7,13]
selling_price =[30,45,20,30,25,30,19,20,10,20] 
sno=[]
cn=[]
cph=[]
profit=0
icart=[]
iweight=[]
iprofit=[]
while True:
    print('who are you ?')
    print('1.owner')
    print('2.customer')
    #owner
    chose = int(input('choose one option: '))
    if chose == 1:
        while True:
            pswd=12345
            pw=int(input('enter your pasword'))
            if pswd==pw:
                print()
                break
            else:
                print('please enter valid pasword:')
        while True:
            print('which one do you want to perform')
            print('1.add')      
            print('2.remove')
            print('3.update')
            print('4.view')
            print('5.view user details')    
            print('6.View Report')
            print('7.exit')
            chose = int(input('choose one option: '))
            if chose==1:
                  add = input('which veg do you want to add: ')
                  if add in veg:
                          print('vegetable is  already in veg')
                  else:
                      veg.append(add)
                      print( veg,'is add to the cart')
                      qty=float(input('How much quantity do you want to add in kgs: '))
                      quantity.append(qty)
                      c_price=float(input('Enter the cost price for the new vegetable: '))
                      cost_price.append(c_price)
                      s_price=float(input('Enter the selling price for the new vegetable: '))
                      selling_price.append(s_price)
            elif chose == 2:
                rv = input('enter which vegetables do you want to remove')
                if rv in veg:
                   idx = veg.index(rv)
                   veg.remove(veg[idx])
                   print(veg)
                   quantity.remove(quantity[idx])
                   print(quantity)
                   cost_price.remove(cost_price[idx])
                   print(cost_price)
                   selling_price.remove(selling_price[idx])
                   print(selling_price)
                else:
                    print(rv,'not available in the list')
            elif chose == 3:
                upd = input('which vegetable do you want to update')
                if upd in veg:
                    idx=veg.index(upd)
                    v = input('enter new vegetables')
                    veg[idx]=v
                    q=float(input('enter quantity'))
                    quantity[idx]=q
                    c=int(input('cost price'))
                    cost_price[idx]=c
                    s=int(input('enter selling price'))
                    selling_price[idx]=s
                else:
                    print(upd,'it is not available')
            elif chose == 4:
                print('*'*10,'INVENTORY','*'*10)
                for m,s in zip(veg,quantity):
                    print(m,s)
            elif chose == 5:
                print('*'*10,'USER DETAILS','*'*10)
                for a,b,c in zip(sno,cn,cph):
                    print(a,b,c)
            elif chose == 6:
                print("*"*10,'TOTAL REVENUE',"*"*10)
                for m,n in zip(veg,quantity):
                    print(m,n)
                print('*'*35)
                print('*'*4,'ITEMS SOLD TODAY','*'*4)
                for a,b,c in zip(icart,iweight,iprofit):
                    print(a,b,c)
                print('*'*26)
                totalprofit=sum(iprofit)
                print('Total Profit is',totalprofit)
            elif chose == 7:
                print('*'*10,'CLOSING THE SHOP','*'*10)
                break
            else:
                print('enter a valid option')

     #customer       
    elif chose == 2:
        bill=0
        c_cart =[]
        weight=[]
        while True:
            print('*'*10,'choose one option','*'*10)
            print('1.add  to cart')
            print('2.remove from cart')
            print('3.modify cart')
            print('4.view cart')
            print('5.billing')
            print('6.exit')
            ch = int(input('chose one option:'))
            if ch == 1:
                while True:
                    vg = input('which vegetable do you want to add: ')
                    if vg in veg:
                        idx=veg.index(vg)
                        qty=float(input('how much quantity do you want in cart: '))
                        
                        if qty<=quantity[idx]:
                            if vg in c_cart:
                                idx1=c_cart.index(vg)
                                weight[idx1]=weight[idx1]+qty
                            else:
                                c_cart.append(vg)
                                weight.append(qty)
                            ch1=input('do want another vegetables(yes,no)?: ')
                            if ch1=='no':
                                print()
                                break
                        else:
                            print(vg,'is out of stock')    
                    else:
                        print(vg,'is not available in cart')
            elif ch == 2:
                rv = input('which vegetable do you want to remove: ')
                if rv in c_cart:
                    idx=c_cart.index(rv)
                    c_cart.pop(idx)
                    weight.pop(idx)
                    print(rv,'is removed from the cart')
                else:
                    print(rv,'is not available')

            elif ch == 3:
                md =input('which vegetable do you want to modify in cart')
                if md in c_cart:
                    qt=float(input('how much quantity do you want'))
                    idx=c_cart.index(md)
                    weight[idx]=qt
                else:
                    print(md,'not in cart')
            elif ch == 4:
                print('*'*10,'exit','*'*10)
                for m,s in zip(c_cart,weight):
                    print(m,s)
            elif ch == 5:
                name=input('enter your name')
                if name in cn:
                    idx=name.index(cn)
                    print('S.No:',sno1[idx])
                    print('Name:',cn[idx])
                    print('Mobli Number:',phno[idx])
                else:
                    cn.append(name)
                    while True:
                        phno = input('enter  your phone number')
                        if len(phno)==10 and phno.isdigit():
                            cph.append(phno)
                            break
                        else:
                            print('please enter valid number')
                    sno.append(len(sno)+1)
                    m1=len(sno)
                    print('S.No:',m1)
                    print('Name:',name)
                    print('Mobli Number:',phno)
                #print('The amount to be paid is',bill)
                for s,m in zip(c_cart,weight):
                    print(s,m)
                    if s in veg:
                        idx=veg.index(s)
                        quantity[idx]=quantity[idx]-m
                        bill=bill+(m*(selling_price[idx]))
                        profit=profit+(m*(selling_price[idx]-cost_price[idx]))
                        i_profit=m*(selling_price[idx]-cost_price[idx])
                    if s in icart:
                        idx1=icart.index(s)
                        iweight[idx1]=iweight[idx1]+m
                        iprofit[idx1]=iprofit[idx1]+i_profit
                    else:
                        icart.append(s)
                        iweight.append(m)
                        iprofit.append(i_profit)
                print('The amount to be paid is',bill)
                c_cart=[]
                weight=[]
                bill=0
            elif ch == 6:
                print('exiting from customer')
                break
