SELECT
    COUNT(*) AS total_rows,
    COUNT(*) FILTER (
        WHERE row_status IS NULL OR TRIM(row_status) = ''
    ) AS blank_rows,
    COUNT(*) FILTER (
        WHERE row_status = 'loaded'
    ) AS loaded_rows,
    COUNT(*) FILTER (
        WHERE row_status = 'loaded_with_correction'
    ) AS corrected_rows,
    COUNT(*) FILTER (
        WHERE row_status = 'set_aside'
    ) AS set_aside_rows,
    COUNT(*) FILTER (
        WHERE row_status = 'set_aside'
          AND (set_aside_reason IS NULL OR TRIM(set_aside_reason) = '')
    ) AS set_aside_without_reason
FROM raw_purchases;
