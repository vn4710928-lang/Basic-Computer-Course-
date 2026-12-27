# 15 — Web Development: HTML, CSS & JavaScript

## How a web page works
A browser requests resources from a server, parses HTML into a document structure, applies CSS and executes JavaScript. HTML provides meaning and structure, CSS controls presentation, and JavaScript adds behaviour.

## HTML essentials
Use semantic elements such as header, nav, main, section, article and footer. Use headings in a logical hierarchy, descriptive link text, labels for forms and alternative text for informative images.

~~~html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>My First Page</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <header><h1>Computer Course</h1></header>
  <main><p>Welcome to my first web page.</p></main>
  <script src="app.js" defer></script>
</body>
</html>
~~~

## CSS essentials
Selectors target elements; declarations set properties. The box model includes content, padding, border and margin. Flexbox and Grid support responsive layouts.

~~~css
* { box-sizing: border-box; }
body { margin: 0; font-family: system-ui, sans-serif; line-height: 1.5; }
main { width: min(92%, 70rem); margin-inline: auto; padding: 2rem 0; }
~~~

## JavaScript essentials
Learn variables, types, operators, conditionals, loops, functions, arrays, objects, events, DOM selection and JSON. Avoid evaluating untrusted strings as code.

~~~javascript
const button = document.querySelector("#greet");
button.addEventListener("click", () => {
  document.querySelector("#message").textContent = "Hello!";
});
~~~

## Developer tools
Use Elements/Inspector to inspect markup and styles, Console to diagnose errors, Network to inspect requests and Accessibility tools to check semantics. Never paste secrets into browser consoles.

## Accessibility and quality
Use keyboard-operable controls, visible focus, adequate contrast, labels, alt text, responsive layouts and meaningful page titles. Test keyboard-only navigation and different viewport sizes.

## Publishing
GitHub Pages can host static websites. Never publish credentials, private API keys, personal data or copyrighted assets without permission.

## Project
Build a responsive course landing page with navigation, module cards and an accessible contact form mock-up. Test keyboard access and mobile layout.

Reference: [MDN Learn Web Development](https://developer.mozilla.org/en-US/docs/Learn_web_development).
