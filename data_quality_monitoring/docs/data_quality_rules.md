# Data Quality Rules

## Completeness
All critical fields must contain values.

Fields:
- Transaction_ID
- Customer_ID
- Transaction_Date
- Amount
- Payment_Type

## Uniqueness
Transaction_ID must be unique across the dataset.

## Validity
Transaction amount must be greater than zero.

## Consistency
Payment type must belong to allowed categories:
- UPI
- Card
- Cash
- NetBanking

## Timeliness
Transaction_Date cannot be a future date.

## Integrity
Duplicate transactions must be detected and removed.