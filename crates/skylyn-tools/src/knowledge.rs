// SPDX-License-Identifier: Apache-2.0

/// Why a value is unavailable; absence is not false or zero.
#[derive(Debug, Clone, PartialEq, Eq)]
pub enum UnknownReason {
    NotObserved,
    InsufficientEvidence,
    Unsupported,
    Unauthorized,
    Other(String),
}

#[derive(Debug, Clone, PartialEq, Eq)]
pub enum Knowledge<T> {
    Known(T),
    Unknown(UnknownReason),
}

impl<T> Knowledge<T> {
    pub fn map<U>(self, f: impl FnOnce(T) -> U) -> Knowledge<U> {
        match self {
            Self::Known(value) => Knowledge::Known(f(value)),
            Self::Unknown(reason) => Knowledge::Unknown(reason),
        }
    }

    pub fn as_ref(&self) -> Knowledge<&T> {
        match self {
            Self::Known(value) => Knowledge::Known(value),
            Self::Unknown(reason) => Knowledge::Unknown(reason.clone()),
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn mapping_unknown_preserves_reason() {
        let value: Knowledge<u32> = Knowledge::Unknown(UnknownReason::NotObserved);
        assert_eq!(
            value.map(|_| panic!("unknown must not call the mapper")),
            Knowledge::<u32>::Unknown(UnknownReason::NotObserved)
        );
    }

    #[test]
    fn known_false_remains_a_known_value() {
        assert_eq!(Knowledge::Known(false).map(|v| !v), Knowledge::Known(true));
    }
}
