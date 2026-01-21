# Contracts - Missioni nello Spazio / Space Missions

## Product Configuration
- **Product ID**: `space-missions-kit`
- **Price**: €9.90 (launch price, was €14.90)
- **Currency**: EUR

---

## API Contracts

### 1. Create Checkout Session
**POST** `/api/checkout/create`

**Request Body:**
```json
{
  "origin_url": "https://example.com",
  "email": "customer@email.com",
  "language": "it" | "en"
}
```

**Response:**
```json
{
  "url": "https://checkout.stripe.com/...",
  "session_id": "cs_test_..."
}
```

### 2. Check Payment Status
**GET** `/api/checkout/status/{session_id}`

**Response:**
```json
{
  "status": "complete" | "open" | "expired",
  "payment_status": "paid" | "unpaid" | "no_payment_required",
  "customer_email": "customer@email.com",
  "amount_total": 990,
  "currency": "eur"
}
```

### 3. Collect Email (Newsletter)
**POST** `/api/email/subscribe`

**Request Body:**
```json
{
  "email": "customer@email.com",
  "language": "it" | "en"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Email registered successfully"
}
```

---

## Database Collections

### 1. `payment_transactions`
```json
{
  "_id": "ObjectId",
  "session_id": "cs_test_...",
  "email": "customer@email.com",
  "amount": 9.90,
  "currency": "eur",
  "status": "pending" | "completed" | "failed",
  "payment_status": "initiated" | "paid" | "unpaid",
  "language": "it" | "en",
  "created_at": "2025-01-21T...",
  "updated_at": "2025-01-21T..."
}
```

### 2. `email_subscribers`
```json
{
  "_id": "ObjectId",
  "email": "customer@email.com",
  "language": "it" | "en",
  "source": "landing_page",
  "created_at": "2025-01-21T..."
}
```

---

## Mock Data to Replace

**File**: `/app/frontend/src/data/mock.js`
- `handleBuyClick` in LandingPage.jsx → Real Stripe checkout
- Success/Cancel URL handling after payment

---

## Frontend-Backend Integration

### On Buy Click:
1. Frontend sends `origin_url` + `email` (optional) + `language`
2. Backend creates Stripe checkout session with fixed price €9.90
3. Backend saves transaction in `payment_transactions` with status "pending"
4. Frontend redirects to Stripe checkout URL

### On Return from Stripe:
1. User returns to `/success?session_id=xxx`
2. Frontend polls `/api/checkout/status/{session_id}`
3. Backend verifies with Stripe and updates `payment_transactions`
4. Frontend shows success message + download instructions
