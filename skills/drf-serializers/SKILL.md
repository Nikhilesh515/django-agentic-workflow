# Skill: DRF Serializers

## When to Load
- Creating or modifying serializers
- Designing API contracts
- Implementing validation

## Key Patterns

### Read/Write Split
```python
class UserReadSerializer(serializers.ModelSerializer):
    full_name = serializers.CharField(source="get_full_name", read_only=True)

    class Meta:
        model = User
        fields = ["id", "email", "full_name", "created_at"]
        read_only_fields = ["id", "created_at"]


class UserWriteSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ["email", "password", "first_name", "last_name"]

    def create(self, validated_data):
        password = validated_data.pop("password")
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user
```

### Nested Writable
```python
class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ["product", "quantity", "price"]


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True)

    class Meta:
        model = Order
        fields = ["id", "customer", "items", "total"]

    def create(self, validated_data):
        items_data = validated_data.pop("items")
        order = Order.objects.create(**validated_data)
        for item_data in items_data:
            OrderItem.objects.create(order=order, **item_data)
        return order
```

### Field-Level Validation
```python
def validate_email(self, value):
    if User.objects.filter(email__iexact=value).exists():
        raise serializers.ValidationError("Email already registered.")
    return value
```

### Object-Level Validation
```python
def validate(self, attrs):
    if attrs["start_date"] > attrs["end_date"]:
        raise serializers.ValidationError("start_date must be before end_date.")
    return attrs
```

## Checklist
- [ ] `Meta.fields` explicit, never `"__all__"`
- [ ] `read_only_fields` for server-managed fields
- [ ] `write_only=True` for passwords/tokens
- [ ] Field-level validation where applicable
- [ ] Object-level validation for cross-field rules
- [ ] `extra_kwargs` for sensitive defaults
- [ ] No business logic in serializer (use services)