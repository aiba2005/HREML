#
# @hre_app.post('/predict/')
# async def predict(hre: HRESchema):
#     hre_dict = hre.dict()
#     gender1 = hre_dict.pop('Gender')
#     gender0_1 = [1 if gender1 == i else 0 for i in gender]
#
#     business1 = hre_dict.pop('BusinessTravel')
#     business0_1= [1 if business1 == i else 0 for i in business_tl]
#
#     department1 = hre_dict.pop('Department')
#     department0_1 = [1 if department1 == i else 0 for i in department]
#
#     educationField1 = hre_dict.pop('EducationField')
#     educationField0_1 = [1 if educationField1 == i else 0 for i in educationField]
#
#     jobRole1 = hre_dict.pop('JobRole')
#     jobRole0_1 = [ 1 if jobRole1 == i else 0 for i in jobRole]
#
#     maritalStatus1 = hre_dict.pop('MaritalStatus')
#     maritalStatus0_1 = [1 if maritalStatus1 == i else 0 for i in maritalStatus]
#
#     overTime1 = hre_dict.pop('OverTime')
#     overTime0_1 = [1 if overTime1 == i else 0 for i in overTime]
#
#
#     features = list(hre_dict.values()) + gender0_1 + business0_1 + department0_1 + educationField0_1 + jobRole0_1 + maritalStatus0_1 + overTime0_1
#
#     scaled_data = scaler.transform([features])
#     pred = model.predict(scaled_data)[0]
#
#     return {"prediction": int(pred)}