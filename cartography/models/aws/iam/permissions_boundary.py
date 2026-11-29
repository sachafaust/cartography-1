from dataclasses import dataclass

from cartography.models.core.common import PropertyRef
from cartography.models.core.relationships import CartographyRelProperties
from cartography.models.core.relationships import CartographyRelSchema
from cartography.models.core.relationships import LinkDirection
from cartography.models.core.relationships import make_target_node_matcher
from cartography.models.core.relationships import TargetNodeMatcher


@dataclass(frozen=True)
class AWSPrincipalToPermissionsBoundaryRelProperties(CartographyRelProperties):
    lastupdated: PropertyRef = PropertyRef("lastupdated", set_in_kwargs=True)


@dataclass(frozen=True)
class AWSPrincipalToPermissionsBoundaryRel(CartographyRelSchema):
    """
    Links an IAM user or role to the managed policy set as its permissions boundary.

    A permissions boundary sets the maximum permissions that the identity-based
    policies of the principal can grant, and grants no permission itself. This is
    why the edge is not `POLICY`: queries that read `POLICY` to find what a
    principal can do must not count a boundary as a grant.

    Cartography reads boundaries from `GetAccountAuthorizationDetails`. When the
    sync can't call that API, it loads no boundary, so a missing edge means that
    the boundary is unknown, not that the principal has none. When the boundary
    document can't be read, the edge and the policy still load. A customer managed
    boundary then has no statements, and an AWS managed boundary keeps the
    statements that an earlier sync loaded.
    """

    target_node_label: str = "AWSPolicy"
    target_node_matcher: TargetNodeMatcher = make_target_node_matcher(
        {"id": PropertyRef("permissions_boundary_arn")},
    )
    direction: LinkDirection = LinkDirection.OUTWARD
    rel_label: str = "HAS_PERMISSIONS_BOUNDARY"
    properties: AWSPrincipalToPermissionsBoundaryRelProperties = (
        AWSPrincipalToPermissionsBoundaryRelProperties()
    )
