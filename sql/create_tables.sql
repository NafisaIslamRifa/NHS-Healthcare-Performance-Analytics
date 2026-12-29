CREATE TABLE IF NOT EXISTS nhs_waiting_times (

    region_code VARCHAR(10) NOT NULL,

    provider_code VARCHAR(15) NOT NULL,

    provider_name TEXT NOT NULL,

    specialty_code VARCHAR(15) NOT NULL,

    specialty_name TEXT NOT NULL,

    total_waiting BIGINT NOT NULL,

    within_18_weeks BIGINT NOT NULL,

    over_52_weeks BIGINT NOT NULL,

    over_65_weeks BIGINT NOT NULL,

    over_78_weeks BIGINT NOT NULL,

    reporting_month DATE NOT NULL,

    over_18_weeks BIGINT NOT NULL,

    performance_pct NUMERIC(5, 2),

    PRIMARY KEY (
        reporting_month,
        provider_code,
        specialty_code
    ),

    CHECK (total_waiting >= 0),

    CHECK (within_18_weeks >= 0),

    CHECK (
        total_waiting =
        within_18_weeks + over_18_weeks
    ),

    CHECK (
        over_18_weeks >= over_52_weeks
        AND over_52_weeks >= over_65_weeks
        AND over_65_weeks >= over_78_weeks
        AND over_78_weeks >= 0
    ),

    CHECK (
        performance_pct BETWEEN 0 AND 100
    )

);

CREATE INDEX IF NOT EXISTS idx_reporting_month
ON nhs_waiting_times(reporting_month);

CREATE INDEX IF NOT EXISTS idx_provider
ON nhs_waiting_times(provider_code);

CREATE INDEX IF NOT EXISTS idx_specialty
ON nhs_waiting_times(specialty_code);

CREATE INDEX IF NOT EXISTS idx_region
ON nhs_waiting_times(region_code);