from django.contrib import admin, messages
from django.contrib.auth.admin import UserAdmin

from .models import Entreprise, Utilisateur

# Register your models here.


class UtilisateurAdmin(UserAdmin):
    exclude = ("user_id",)
    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": (
                    "username",
                    "email",
                    "role",
                    "telephone",
                    "password1",
                    "password2",
                ),
            },
        ),
    )
    fieldsets = UserAdmin.fieldsets + (
        ("Infos supplémentaires", {"fields": ("role", "telephone")}),
    )

    list_display = (
        "user_id",
        "username",
        "first_name",
        "last_name",
        "role",
        "email",
        "is_active",
    )
    ordering = ("-user_id",)
    list_filter = ("role", "is_active", "is_staff")
    search_fields = ("username",)
    list_per_page = 2
    list_editable = ("role", "username")
    actions = ("activer_utilisateurs", "desactiver_utilisateurs", "basculer_statut")

    # Actions personnalisées : sélectionner un ou plusieurs utilisateurs dans la
    # liste, choisir l'action dans le menu déroulant "Action", puis cliquer "Go".

    @admin.action(description="Activer les utilisateurs sélectionnés")
    def activer_utilisateurs(self, request, queryset):
        # update() exécute une seule requête SQL (sans appeler save()/full_clean())
        nb = queryset.update(is_active=True)
        self.message_user(
            request, f"{nb} utilisateur(s) activé(s) avec succès.", messages.SUCCESS
        )

    @admin.action(description="Désactiver les utilisateurs sélectionnés")
    def desactiver_utilisateurs(self, request, queryset):
        # Empêcher l'admin connecté de se désactiver lui-même
        if queryset.filter(pk=request.user.pk).exists():
            self.message_user(
                request,
                "Vous ne pouvez pas désactiver votre propre compte.",
                messages.WARNING,
            )
            queryset = queryset.exclude(pk=request.user.pk)
        nb = queryset.update(is_active=False)
        self.message_user(
            request, f"{nb} utilisateur(s) désactivé(s) avec succès.", messages.SUCCESS
        )

    @admin.action(description="Inverser le statut actif des utilisateurs sélectionnés")
    def basculer_statut(self, request, queryset):
        queryset = queryset.exclude(pk=request.user.pk)
        actifs = list(queryset.filter(is_active=True).values_list("pk", flat=True))
        inactifs = list(queryset.filter(is_active=False).values_list("pk", flat=True))
        Utilisateur.objects.filter(pk__in=actifs).update(is_active=False)
        Utilisateur.objects.filter(pk__in=inactifs).update(is_active=True)
        self.message_user(
            request,
            f"{len(inactifs)} activé(s), {len(actifs)} désactivé(s).",
            messages.SUCCESS,
        )


admin.site.register(Utilisateur, UtilisateurAdmin)
admin.site.register(Entreprise)
