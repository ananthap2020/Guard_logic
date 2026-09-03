const express = require("express")
const userModel=require("../../module/userModule")
const router= express.Router()
router.post("/createuser",async(req,res)=>{
    try {
        const createUser=await userModel.create(req.body)
        res.json(createUser)
    } catch (error) {
        res.json(error)
    }
})
router.get("/getproperty",async(req,res)=>{
    try{
        const getallusers=await userModel.find()
        res.json(getallusers)
    } catch(error){
        res.json(error)
    }
})
module.exports=router;