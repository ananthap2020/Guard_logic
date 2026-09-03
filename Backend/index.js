const express = require("express");
// const { default: mongoose } = require("mongoose");
const userRoute=require("./module/routes/userRoute")
const mongoose=require("mongoose")
const app=express();
const PORT=9000;
app.use(express.json())
app.use("/",userRoute)
mongoose.connect("mongodb+srv://ananthap2020:ananthap2020@cluster51420.zyhwm.mongodb.net/?retryWrites=true&w=majority&appName=Cluster51420")
try {
    console.log("mongodb connected successfully")
} catch (error) {
    
}
app.listen(PORT,()=>{
    console.log(`ser is running on port ${PORT}`)
})