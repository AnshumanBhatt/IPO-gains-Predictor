export interface Subscription {
    qib: number;
    hni: number;
    rii: number;
    total: number;
}

export interface Prediction {
    prob_loss: number;
    prob_flat: number;
    prob_moderate: number;
    prob_high: number;
    predicted_class: string;
}

export interface IPO {
    id: number;
    name: string;
    issue_size: number;
    offer_price_min: number;
    offer_price_max: number;
    open_date: string;
    close_date: string;
    listing_date?: string;
    subscription?: Subscription;
    prediction?: Prediction;
}
