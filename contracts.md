# Contracts - Missioni nello Spazio / Space Missions

## Product Configuration
- **Product ID**: `space-missions-kit`
- **Price**: €9.90 (launch price, was €14.90)
- **Currency**: EUR
- **Status**: STANDBY (Payment integration on hold)

---

## Current Implementation (STANDBY MODE)

### Email Collection API (ACTIVE)
**POST** `/api/email/subscribe`

**Request Body:**
```json
{
  "email": "customer@email.com",
  "language": "it" | "en",
  "source": "coming_soon_modal"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Iscrizione completata!" | "Successfully subscribed!"
}
```

### Get Subscribers (Admin)
**GET** `/api/email/subscribers`

**Response:** List of all subscribers

### Get Subscribers Count
**GET** `/api/email/subscribers/count`

**Response:**
```json
{
  "count": 42
}
```

---

## Database Collections

### `email_subscribers` (ACTIVE)
```json
{
  "id": "uuid",
  "email": "customer@email.com",
  "language": "it" | "en",
  "source": "coming_soon_modal",
  "created_at": "2025-01-21T..."
}
```

---

## Future: PayPal Integration (ON HOLD)

When ready to activate payments:
1. Obtain PayPal Client ID & Secret from developer.paypal.com
2. Add credentials to backend .env
3. Implement checkout endpoints
4. Create `payment_transactions` collection

---

## Frontend Components

| Component | Purpose |
|-----------|---------|
| ComingSoonModal | Email collection popup |
| LandingPage | Main page with all sections |
| Header | Navigation + language toggle |
| HeroSection | Main CTA + value prop |
| BenefitsSection | 3 key benefits |
| WhatsInsideSection | Kit contents (3 missions) |
| HowItWorksSection | 3-step process |
| PricingSection | Price + features |
| FAQSection | 4 FAQs with accordion |
| Footer | Links + copyright |
