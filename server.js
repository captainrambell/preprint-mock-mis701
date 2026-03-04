const express = require('express');
const path = require('path');
const app = express();

app.use(express.static(path.join(__dirname, 'public')));

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(`BacMock running on port ${PORT}`);
});
```

Then put your `index.html` inside a folder called **`public/`**.

Your final folder structure should look like this:
```
bacmock-app/
├── public/
│   └── index.html
├── server.js
├── package.json
└── README.md