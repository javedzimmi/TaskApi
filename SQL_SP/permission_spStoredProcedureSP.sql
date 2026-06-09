USE [TaskMangement]
GO

SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO

CREATE OR ALTER PROC [dbo].[permission_sp]
    @searchterm         VARCHAR(255) = '',
    @loggedInUserEmail  VARCHAR(50) = '',
    @whereCondition     NVARCHAR(MAX) = '',
    @pageNumber         INT = 0,
    @pagination         INT = 10,
    @orderbyName        VARCHAR(MAX) = 'id',
    @sortedby           VARCHAR(100) = 'DESC'
AS
BEGIN
    SET NOCOUNT ON;

    BEGIN TRY
        DECLARE @SQL            NVARCHAR(MAX) = N'';
        DECLARE @CountSQL       NVARCHAR(MAX) = N'';
        DECLARE @WhereClause    NVARCHAR(MAX) = N'';
        DECLARE @OrderByClause  NVARCHAR(MAX) = N'';
        DECLARE @Offset         INT = 0;
        DECLARE @ViewName       SYSNAME;

        -- View
        SET @ViewName = N'permissions';

        -- Offset calculation
        SET @Offset = ISNULL(@pageNumber, 0) * ISNULL(@pagination, 10);

        -- Sort validation
        IF (UPPER(ISNULL(@sortedby, 'DESC')) NOT IN ('ASC', 'DESC'))
            SET @sortedby = 'DESC';

        IF ISNULL(@orderbyName, '') = ''
            SET @orderbyName = 'id';

        SET @OrderByClause = @orderbyName + N' ' + @sortedby;

        -- WHERE clause
        SET @WhereClause = N'
        WHERE
        (
            @searchterm = ''''
            OR module LIKE ''%'' + @searchterm + ''%''
			OR action LIKE ''%'' + @searchterm + ''%''
            OR name LIKE ''%'' + @searchterm + ''%''
            OR created_at LIKE ''%'' + @searchterm + ''%''
            OR created_by LIKE ''%'' + @searchterm + ''%''
            OR updated_at LIKE ''%'' + @searchterm + ''%''
            OR updated_by LIKE ''%'' + @searchterm + ''%''
           
        )';

        -- Additional filter
        IF ISNULL(@whereCondition, '') <> ''
        BEGIN
            SET @WhereClause = @WhereClause + N' AND (' + @whereCondition + N')';
        END;

        -- COUNT QUERY
        SET @CountSQL = N'
        SELECT COUNT(1) AS TotalRecords
        FROM ' + @ViewName + N'
        ' + @WhereClause;

        -- MAIN QUERY
        SET @SQL = N'
        SELECT * FROM ' + @ViewName + N'
        ' + @WhereClause;

        -- EXPORT MODE (no pagination)
        IF (@pageNumber = -1 AND @pagination = -1)
        BEGIN
            SET @SQL = @SQL + N'
            ORDER BY ' + @OrderByClause;
        END
        ELSE
        BEGIN
            SET @SQL = @SQL + N'
            ORDER BY ' + @OrderByClause + N'
            OFFSET @Offset ROWS
            FETCH NEXT @pagination ROWS ONLY';
        END

        -- EXECUTE COUNT
        EXEC sp_executesql
            @CountSQL,
            N'@searchterm VARCHAR(255)',
            @searchterm = @searchterm;

        -- EXECUTE DATA
        EXEC sp_executesql
            @SQL,
            N'@searchterm VARCHAR(255), @Offset INT, @pagination INT',
            @searchterm = @searchterm,
            @Offset = @Offset,
            @pagination = @pagination;

    END TRY
    BEGIN CATCH
        DECLARE @ErrMsg NVARCHAR(4000) = ERROR_MESSAGE();
        RAISERROR(@ErrMsg, 16, 1);
    END CATCH
END
GO


/*exec [dbo].[permission_sp]
    @searchterm         = 'user',
   -- @loggedInUserEmail  VARCHAR(50) = '',
    --@whereCondition     NVARCHAR(MAX) = '',
    @pageNumber         = 0,
    @pagination        = 100,
    @orderbyName      = 'id',
    @sortedby            = 'DESC'
	
 