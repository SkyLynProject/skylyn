// SPDX-License-Identifier: Apache-2.0
//! Small dimensional arithmetic helpers. No universal utility score.

/// The domain identifies the measurement basis (e.g. world/game rules,
/// actor-time aggregation scope, or a particular currency).
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Unit {
    pub domain: String,
    pub symbol: String,
}

#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Quantity {
    pub unit: Unit,
    pub value: u64,
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum QuantityError {
    IncompatibleUnit,
    Overflow,
    Insufficient,
}

impl Quantity {
    pub fn checked_add(&self, rhs: &Self) -> Result<Self, QuantityError> {
        if self.unit != rhs.unit {
            return Err(QuantityError::IncompatibleUnit);
        }
        let value = self
            .value
            .checked_add(rhs.value)
            .ok_or(QuantityError::Overflow)?;
        Ok(Self {
            unit: self.unit.clone(),
            value,
        })
    }

    pub fn checked_sub(&self, rhs: &Self) -> Result<Self, QuantityError> {
        if self.unit != rhs.unit {
            return Err(QuantityError::IncompatibleUnit);
        }
        let value = self
            .value
            .checked_sub(rhs.value)
            .ok_or(QuantityError::Insufficient)?;
        Ok(Self {
            unit: self.unit.clone(),
            value,
        })
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn q(domain: &str, symbol: &str, value: u64) -> Quantity {
        Quantity {
            unit: Unit {
                domain: domain.into(),
                symbol: symbol.into(),
            },
            value,
        }
    }

    #[test]
    fn same_unit_addition_and_subtraction() {
        let a = q("game", "tick", 12);
        let b = q("game", "tick", 5);
        assert_eq!(a.checked_add(&b), Ok(q("game", "tick", 17)));
        assert_eq!(a.checked_sub(&b), Ok(q("game", "tick", 7)));
    }

    #[test]
    fn rejects_distinct_measurement_bases() {
        let game = q("simulation", "tick", 10);
        let actor = q("actor-time", "tick", 10);
        let cpu = q("runtime", "ms", 10);
        assert_eq!(
            game.checked_add(&actor),
            Err(QuantityError::IncompatibleUnit)
        );
        assert_eq!(game.checked_add(&cpu), Err(QuantityError::IncompatibleUnit));
    }

    #[test]
    fn arithmetic_reports_limits() {
        let a = q("world", "ore", u64::MAX);
        let b = q("world", "ore", 1);
        assert_eq!(a.checked_add(&b), Err(QuantityError::Overflow));
        assert_eq!(b.checked_sub(&a), Err(QuantityError::Insufficient));
    }
}
