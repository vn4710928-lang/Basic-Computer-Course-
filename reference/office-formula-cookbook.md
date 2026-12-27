# Spreadsheet Formula Cookbook

Examples use Excel/Google Sheets-style notation. Function names, separators and availability can vary by product, locale and version. Use fictional practice data.

## Arithmetic and summary
| Goal | Example |
|---|---|
| Add a range | =SUM(B2:B20) |
| Average | =AVERAGE(B2:B20) |
| Smallest / largest | =MIN(B2:B20) / =MAX(B2:B20) |
| Count numeric cells | =COUNT(B2:B20) |
| Count non-empty cells | =COUNTA(A2:A20) |
| Round | =ROUND(B2,2) |
| Absolute value | =ABS(B2) |
| Remainder | =MOD(B2,5) |

## Conditions and conditional summaries
| Goal | Example |
|---|---|
| One condition | =IF(C2>=40,"Pass","Review") |
| Multiple conditions | =IFS(C2>=80,"A",C2>=60,"B",C2>=40,"C",TRUE,"Needs review") |
| AND / OR | =AND(B2>0,C2>0) |
| Count matching rows | =COUNTIF(A2:A20,"Delhi") |
| Sum matching rows | =SUMIF(A2:A20,"Delhi",B2:B20) |
| Multiple conditions | =COUNTIFS(A2:A20,"Delhi",B2:B20,">=100") |
| Conditional sum | =SUMIFS(C2:C20,A2:A20,"Delhi",B2:B20,">=100") |
| Handle errors | =IFERROR(A2/B2,0) |

## Text
| Goal | Example |
|---|---|
| Length | =LEN(A2) |
| First characters | =LEFT(A2,3) |
| Last characters | =RIGHT(A2,4) |
| Middle characters | =MID(A2,2,5) |
| Remove extra spaces | =TRIM(A2) |
| Upper / lower | =UPPER(A2) / =LOWER(A2) |
| Join text | =CONCAT(A2," ",B2) |
| Replace text | =SUBSTITUTE(A2,"old","new") |

## Dates and time
| Goal | Example |
|---|---|
| Current date | =TODAY() |
| Current date and time | =NOW() |
| Extract year/month/day | =YEAR(A2), =MONTH(A2), =DAY(A2) |
| Days between dates | =B2-A2 |
| End of month | =EOMONTH(A2,0) |

## Lookup and analysis
| Goal | Example |
|---|---|
| Modern lookup | =XLOOKUP(E2,A2:A20,B2:B20,"Not found") |
| Classic vertical lookup | =VLOOKUP(E2,A2:C20,3,FALSE) |
| INDEX + MATCH | =INDEX(C2:C20,MATCH(E2,A2:A20,0)) |
| Rank | =RANK.EQ(B2,$B$2:$B$20) |
| Filter rows (supported versions) | =FILTER(A2:C20,C2:C20="Delhi") |
| Unique values (supported versions) | =UNIQUE(A2:A20) |

## Reference behaviour
- A1 is relative and changes when copied.
- $A$1 is absolute and stays fixed.
- $A1 fixes the column; A$1 fixes the row.
- Named ranges can make complex formulas easier to read.

## Spreadsheet quality rules
Use one header row, one record per row and one field per column. Keep raw data separate from summaries. Avoid merged cells in source data. Validate inputs, check duplicates and blanks, document units and independently verify important totals.

## Practice
Build a fictional monthly expense table. Calculate totals by category, average monthly expense, highest expense and a conditional warning when a category exceeds a budget.
