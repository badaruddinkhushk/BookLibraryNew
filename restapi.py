from flask import Flask,request
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column,sessionmaker
from sqlalchemy import Integer,Float,String,Boolean
from flask import jsonify
import random 

class Base(DeclarativeBase):
    pass


db=SQLAlchemy(model_class=Base)


class cafes_data(db.Model):
    can_take_calls:Mapped[bool] = mapped_column(Boolean)
    coffee_price:Mapped[int] = mapped_column(Integer)
    has_sockets:Mapped[bool] = mapped_column(Boolean)
    has_toilets:Mapped[bool]=mapped_column(Boolean)
    has_wifi:Mapped[bool]=mapped_column(Boolean)
    id:Mapped[int]=mapped_column(Integer,nullable=False,unique=True)
    img_url:Mapped[str]=mapped_column(String)
    location:Mapped[str]=mapped_column(String)
    map_url:Mapped[str]=mapped_column(String)
    name:Mapped[str]=mapped_column(String,nullable=False,primary_key=True,unique=True)
    seats:Mapped[int]=mapped_column(Integer)


app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///cafes.db"
db.init_app(app)


# with app.app_context():
#     add_record=cafes_data(can_take_calls=False,coffee_price=23,has_sockets=True,has_toilets=True,has_wifi=True,id=15,img_url="sdasdsadsadasdsadasdasdasd",location='hyderabad3',
#     map_url="sdadasd",name="dua resturant3",seats=300)
#     db.session.add(add_record)
#     db.session.commit()


@app.route('/random')
def get_randcafe():
    randomnum= 0
    with app.app_context():
        getcafe=db.session.execute(db.select(cafes_data)).scalars().all()
        for i in range(0,random.randint(0,len(getcafe))):
            randomnum = i
        random_cafe=getcafe[randomnum]
        return jsonify(
            cafe={
            'can_take_calls':random_cafe.can_take_calls,
            'coffee_price':random_cafe.coffee_price,
            'has_sockets':random_cafe.has_sockets,
            'has_wifi':random_cafe.has_wifi,
            'has_toilets':random_cafe.has_toilets,
            'id':random_cafe.id,
            'img_url':random_cafe.img_url,
            'location':random_cafe.location,
            'map_url':random_cafe.map_url,
            'name':random_cafe.name,
            'seats':random_cafe.seats
            }
        )

@app.route('/all')
def all_cafes():
    output=[]
    with app.app_context():
        all_cafes=db.session.execute(db.select(cafes_data)).scalars()
        all_cafes=all_cafes.all()
        for data in all_cafes:
            all_cafes_dict={}
            all_cafes_dict['can_take_calls']=data.can_take_calls
            all_cafes_dict['coffee_price']=data.coffee_price
            all_cafes_dict['has_sockets']=data.has_sockets
            all_cafes_dict['has_wifi']=data.has_wifi
            all_cafes_dict['has_toilets']=data.has_toilets
            all_cafes_dict['id']=data.id
            all_cafes_dict['img_url']=data.img_url
            all_cafes_dict['location']=data.location
            all_cafes_dict['map_url']=data.map_url
            all_cafes_dict['name']=data.name
            all_cafes_dict['seats']=data.seats
            output.append(all_cafes_dict)
        return jsonify(
        cafes=[data for data in output]
        ) 

@app.route('/search')
def search_by_location():
    output=[]
    with app.app_context():
        location=request.args.get('location')
        all_cafes=db.session.execute(db.select(cafes_data).where(cafes_data.location==location)).scalars()
        all_cafes=all_cafes.all()
        for data in all_cafes:
            all_cafes_dict={}
            all_cafes_dict['can_take_calls']=data.can_take_calls
            all_cafes_dict['coffee_price']=data.coffee_price
            all_cafes_dict['has_sockets']=data.has_sockets
            all_cafes_dict['has_wifi']=data.has_wifi
            all_cafes_dict['has_toilets']=data.has_toilets
            all_cafes_dict['id']=data.id
            all_cafes_dict['img_url']=data.img_url
            all_cafes_dict['location']=data.location
            all_cafes_dict['map_url']=data.map_url
            all_cafes_dict['name']=data.name
            all_cafes_dict['seats']=data.seats
            output.append(all_cafes_dict)
        if output:
            return jsonify(
            cafe=[data for data in output]
            )
        else:
            return jsonify(
                error={
                    "Not Found":"Sorry, we don't have cafe with this location,404"
                }
            )


@app.route('/add',methods=['POST'])
def add_cafe():
    new_cafe=cafes_data(
        can_take_calls=bool(request.form.get('takecalls')),
        coffee_price=request.form.get('coffeeprice'),
        has_sockets=bool(request.form.get('sockets')),
        has_wifi=bool(request.form.get('wifi')),
        has_toilets=bool(request.form.get('toilets')),
        id=request.form.get('id_cafe'),
        img_url=request.form.get('imgurl'),
        location=request.form.get('location'),
        map_url=request.form.get('mapurl'),
        name=request.form.get('cafename'),
        seats=request.form.get('seats')
        )
    db.session.add(new_cafe)
    db.session.commit()
    return jsonify(
        response={
                    'Success':"Successfully Inserted the new cafe"
                }
            )


@app.route('/update_price/<cafename>',methods=['PATCH'])
def update_coffeeprice(cafename):
    new_updateprice=request.args.get('updateprice') 
    try:
        with app.app_context():
            cafe=db.session.get(cafes_data,cafename)
            cafe.coffee_price=new_updateprice
            db.session.commit()
            return jsonify(Success={'success':'Successfully Updated coffeeprice'}),200
    except AttributeError:
        return jsonify(Error={'NotFound':'Not Found Cafe with this name Sorry Try Again!'}),404


@app.route('/delete/<cafename>',methods=['DELETE'])
def delete_cafe(cafename):
    apikey=request.args.get('apikey')
    # db_session=sessionmaker()
    if apikey=="TopSecretAPIkey":
        try:
            with app.app_context():
                cafe=db.session.get(cafes_data,cafename)
        except AttributeError:
            return jsonify(Error={'NotFound':'Not Found Cafe with this name Sorry Try Again!'}),404
        else:
            db.session.delete(cafe)
            db.session.commit()
            return jsonify(Success={'success':'Successfully Deleted Cafe from database.'}),200 
    else:
        return jsonify(Error='Error:Api Key is not correct! Try Again Enter Valid Secret ApiKey.'),404

    