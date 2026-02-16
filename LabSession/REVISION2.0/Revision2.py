# Flask
# Framework to build backend server using Python

# request
# Used to read data sent by client

# jsonify
# Converts Python → JSON (API language)



from flask import Flask, request, jsonify


# Create Server
app =Flask(__name__)

# Database(Fake)
# This is your temporary database
# Data stored in RAM
# When server stops → data gone

users_data =[]

@app.route('/users',methods=['POST'])
def add_user():
    # Extract JSON body from request
    data=request.json
    users_data.append(data)
    return jsonify({"message":"User added","data":data}),201
    #201 = Created (HTTP Status Code)
@app.route('/users',methods=['GET'])
def get_users():
    return jsonify(users_data),200
@app.route('/users/<int:index>',methods=['PUT'])
def update_user(index):
    data=request.json
    if index<len(users_data):
        users_data[index]=data
        return jsonify({"message":"User updated","data":data}),200
    return jsonify({"message":"User not found"}),404
@app.route('users/<int:index>',methods=['DELETE'])
def delete_user(index):
    data=request.json
    if index in len(users_data):
        users



