const { mdToPdf } = require('md-to-pdf');
const path = require('path');

async function convertToPdf() {
    const inputFile = path.join(__dirname, 'Multan_FastFood_Research_Final.md');
    const outputFile = path.join(__dirname, 'Multan_FastFood_Research.pdf');

    console.log('Converting Markdown to PDF...');
    console.log('Input:', inputFile);
    console.log('Output:', outputFile);

    try {
        const pdf = await mdToPdf(
            { path: inputFile },
            {
                dest: outputFile,
                pdf_options: {
                    format: 'A4',
                    margin: {
                        top: '20mm',
                        bottom: '20mm',
                        left: '25mm',
                        right: '25mm'
                    },
                    printBackground: true
                },
                stylesheet: [],
                css: `
                    @page {
                        margin: 20mm 25mm;
                    }
                    body {
                        font-family: 'Times New Roman', Times, serif;
                        font-size: 12pt;
                        line-height: 1.5;
                        text-align: justify;
                        color: #000;
                    }
                    /* First paragraph - Title styling */
                    body > p:first-of-type {
                        text-align: center;
                        font-weight: bold;
                        color: #000;
                        font-size: 14pt;
                        margin-top: 50px;
                        margin-bottom: 300px;
                    }
                    /* Second paragraph - Author name */
                    body > p:nth-of-type(2) {
                        text-align: center;
                        font-weight: bold;
                        font-style: italic;
                        margin-top: 200px;
                    }
                    hr {
                        page-break-after: always;
                        border: none;
                        margin: 0;
                    }
                    strong {
                        color: #000;
                        font-weight: bold;
                    }
                    h1, h2, h3, h4 {
                        color: #000;
                        font-weight: bold;
                    }
                    em {
                        font-style: italic;
                        color: #000;
                    }
                    table {
                        width: auto;
                        border-collapse: collapse;
                        margin: 15px auto;
                        font-size: 11pt;
                    }
                    th, td {
                        border: 1px solid #000;
                        padding: 5px 15px;
                        text-align: center;
                    }
                    th {
                        font-weight: bold;
                        background-color: transparent;
                    }
                    p {
                        text-align: justify;
                        text-indent: 0.5in;
                        margin-bottom: 10px;
                    }
                    ol, ul {
                        margin-left: 20px;
                    }
                    li {
                        margin-bottom: 5px;
                    }
                `
            }
        );

        if (pdf) {
            console.log('\n✓ PDF created successfully!');
            console.log('File saved to:', outputFile);
        }
    } catch (error) {
        console.error('Error converting to PDF:', error.message);
    }
}

convertToPdf();
