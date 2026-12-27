# QR Code Generator

A simple, fast, and clean web application to generate QR codes for any URL or text.

**Live:** https://qr-code-generator-lb3z.onrender.com/

**Privacy tip:** The hosted app sends your text to the server to generate the QR code. Avoid entering passwords, private links, or access tokens. Anyone who scans the image can also read the encoded text.

After generating a code, select **Download QR Code** to save the PNG.

## Generate a QR code from JavaScript

Run this example in the browser console on the [live app](https://qr-code-generator-lb3z.onrender.com/). It sends a URL to `POST /generate` and displays the resulting QR code below the form.

```js
const response = await fetch("/generate", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ url: "https://example.com" })
})
const data = await response.json()
if (!response.ok) throw new Error(data.error)

const image = new Image()
image.alt = "QR code for example.com"
image.src = `data:image/png;base64,${data.qr_code}`
document.body.append(image)
```

The `url` field also accepts plain text. The server trims surrounding whitespace and returns a Base64-encoded PNG in `qr_code`. If the JSON object omits `url` or the string is blank, the server returns HTTP 400 with `{"error":"URL is required"}`.

## Coming Soon

- Allow custom foreground and background colors.
- Support for WiFi, vCard, and SMS QR codes.

## Suggest a feature

Have another QR code format or customization option in mind? [Open a feature request](https://github.com/itsjayeshk/QR_Code_Generator/issues/new) and describe what you want to scan, what should happen after scanning, and which device or app you use. Use fictional data in examples.
