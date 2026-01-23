import express from 'express';
import cors from 'cors';
import { spawn } from 'child_process';
// import { google } from 'googleapis';

const app = express();
app.use(express.json());

// const oAuth2Client = new google.auth.OAuth2(
//     "***********************************",
//     "http://localhost:5173"
// )

app.use(cors({
  origin: ["*", "http://localhost:5173"], // frontend URL
  credentials: true                // allow cookies
}))

// app.post('/login',async (req,res)=>{
//     const code = req.query.code;
//     const {tokens} = await oAuth2Client.getToken(code)
//     oAuth2Client.setCredentials(tokens);
   
//     const oauth2 = google.oauth2({
//       version: "v2",
//       auth: oAuth2Client,
//     });
//     const userInfo = await oauth2.userinfo.get();
    
// })

app.post('/mail_check', async(req, res)=>{
  console.log(req.body);
  const {mail} = req.body;

  let python = spawn(
    "python3",
    ["./spam_predict.py"]
  );


  python.stdin.write(mail);

  python.stdin.end();

  python.stdout.on("data", (data) => {
      // console.log(data.toString())
      res.send(data.toString());
  });

  python.stderr.on("data", (data) => {
      console.error(`error: ${data}`);
  }); 
})
app.post('/offensive_check', async(req, res)=>{
  const {mail} = req.body;

  let python = spawn(
    "python3",
    ["./offensive_predict.py"]
  );

  python.stdin.write(mail);

  python.stdin.end();

  python.stdout.on("data", (data) => {
      res.send(data.toString());
  });

  python.stderr.on("data", (data) => {
      console.error(`error: ${data}`);
  }); 
})

app.listen(3000, ()=>{
    console.log(`Server running on port ${3000}`);
})