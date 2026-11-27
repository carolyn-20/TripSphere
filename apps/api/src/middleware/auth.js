const jwt=require('jsonwebtoken');
const secret=process.env.JWT_SECRET||'dev_secret_change_me';
function auth(req,res,next){const token=(req.headers.authorization||'').replace(/^Bearer\s+/i,'');if(!token)return res.status(401).json({error:'Authentication required'});try{req.user=jwt.verify(token,secret);next()}catch{return res.status(401).json({error:'Invalid or expired token'})}}
function roles(...allowed){return(req,res,next)=>{if(!req.user||!allowed.includes(req.user.role))return res.status(403).json({error:'Insufficient permissions'});next()}}
module.exports={auth,roles,secret};
