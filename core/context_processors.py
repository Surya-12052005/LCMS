def configurations(request):
    return {
        'configurations': [
            'hearing_purpose',
            'court',
            'case_type',
            'expense_type',
            'police_station',
            'client_side',
        ]
    }
